"""Research answer: what a flat load of a stated size paid for day-ahead energy, and the CO2 it carried, grid against grid.

Chain 910 (14 December 2026, the thirty's b01 and b02). A flat load takes the same MW in every hour. On each public grid
(ERCOT, CAISO, SPP) its cost is the day-ahead hourly price at the grid's main hubs, as the flat-load card reads them
(flat_load_spread_grids: ERCOT's hub average HB_HUBAVG; the plain mean of CAISO's SP15 and NP15; of SPP's North and South
hubs), and its CO2 is that hour's energy at the balancing authority's average rate (carbon_intensity_hourly,
intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh; ERCO, CISO, SWPP), the rate the
decision record uses. The answer gives what the question asks: the dollars, the tons, or both. The period is a calendar
year named, or the twelve whole months to the latest whole month every series asked for holds, on the UTC clock. A grid is
in the answer only when it holds what is asked (a price, a rate, or both in the same hour) in at least 95 percent of the
period's hours; one that does not is named with its count and left out. The grids kept are then compared over the same
hours, those every kept grid holds, and the count of those hours is on the card: the dollars and tons are of those hours,
not of the whole period, and no missing hour is filled. Day-ahead energy only: no transmission, capacity, delivery or
ancillary charge. The rate is the grid's average in the hour, not the marginal plant's, and a flat load added to a grid
would not change emissions by this amount. NYISO, ISO-NE and MISO are held under a license the ERW does not have and are
not read; PJM's prices are not in the warehouse.

Session 23027 (the fourth thirty's fc01 and fc02): when the question asks for the marginal rate, the same hours are also
given at EPA AVERT's marginal rate (research_marginal.py: epa_avert_marginal_co2_hourly, the mean of 2023's hours with
the hour's month and local standard hour, the decision record's rule), for ERCOT and CAISO, the two regions that table
holds. The average rate stays beside it when the question asks for the average or for both rates. A grid named with no
marginal rate held (SPP) is left out by name; a machine without the table refuses with the table's name. The card says
what the marginal rate is not (the 2023 fossil fleet's, by hour of day and month, short-run) and that a large load in
every hour is not the small change a marginal rate reads.
"""

import os
import re

import pandas as pd

import research_marginal as rm
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "flat_load_dollars_tons"
TITLE = "A FLAT LOAD ON EACH GRID: DOLLARS AND TONS OF CO2"
ASKS = ("What did a flat load of a stated size pay for day-ahead energy, and how much CO2 did it carry at the grid's average hourly rate, "
        "on ERCOT, CAISO and SPP, over a year named or the last twelve whole months (and, when the marginal rate is asked for, at EPA AVERT's "
        "marginal rate on ERCOT and CAISO)?")
EXAMPLE = "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 did it carry?"
# " mw " with its spaces: engine.words pads every word, and "mwh" must not match (the flat-load card's own question says "USD per MWh").
# Four groups: a question that also names ERCOT and day-ahead prices would otherwise go to the hub price answer (three groups), which
# covers one grid's hub and refuses the others as places it does not cover (the thirty's b01)
MATCH = [("flat", "baseload", "round-the-clock", "around the clock", "24/7", "constant load"), (" load",), (" mw ", "megawatt"),
         ("paid", " pay", "cost", " tons", "tonnes", "co2", "carbon", "dollar", "emission", " bill", "spend")]
AVOID = ("batter", "storage", "forecast", "on-site", "onsite", "behind the meter", "gas turbine", "retail", "tariff", "delivered")
# chain 910 (the twenty near neighbours, n02): a span this answer does not read. "Last summer" was given the last twelve months
SPAN_NOT_READ = re.compile(r"\b(summer|winter|spring|autumn|last fall|this fall|in the fall|quarter|q[1-4]|week|weekend|weekday|yesterday|today|this year|"
                           r"year to date|so far|last year|each month|by month|per month|monthly|each day|per day|daily|peak hours?|on peak|off peak|"
                           r"overnight|at night|evening|morning|midday|"
                           # chain 910 (session 23034, the fifth thirty's gc02): "which month of 2025 cost a flat load the most" was given the year's total
                           r"(?:which|what|every|a single|one) months?|month by month|"
                           r"(?:dearest|cheapest|costliest|priciest|worst|best|highest|lowest|cleanest|dirtiest|most expensive|least expensive) months?)\b")
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"price", "cost", "pay", "load", "emission", "carbon intensit", "bill", "spend"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices", "carbon_intensity_hourly", rm.TABLE]
READS = {"iso_hub_prices_history": ["CAISO", "SPP"], "iso_dam_hub_prices": ["CAISO", "ERCOT", "SPP"]}
HUBS = {"ERCOT": [("ercot_dam", "HB_HUBAVG")], "CAISO": [("caiso_dam", "TH_SP15_GEN-APND"), ("caiso_dam", "TH_NP15_GEN-APND")],
        "SPP": [("spp_dam", "SPPNORTH_HUB"), ("spp_dam", "SPPSOUTH_HUB")]}
BA = {"ERCOT": "eia930:ERCO", "CAISO": "eia930:CISO", "SPP": "eia930:SWPP"}
NAMED = {"ERCOT": ("ercot", "texas"), "CAISO": ("caiso", "california"), "SPP": ("spp", "southwest power pool")}
CI_TABLE, CI_VARIABLE = "carbon_intensity_hourly", "intensity_demand"
FLOOR = 0.95          # a grid is kept when it holds what is asked in this share of the period's hours
CSV_NAME = "erw_2026_research_flat_load_dollars_tons.csv"
USD_WORDS = ("paid", " pay", "cost", "dollar", " bill", "spend", "price", "usd")
CO2_WORDS = (" tons", "tonnes", "co2", "carbon", "emission")
HELD_WORDS = {"price": "a day-ahead price", "co2": "an hourly CO2 rate", "both": "a day-ahead price and an hourly CO2 rate in the same hour"}
# chain 910 (session 23027, the fourth thirty's fc01 and fc02): the marginal rate beside the average, where EPA AVERT's hourly table holds
# the grid's region (ERCOT, CAISO); "co2m" is that measure, and it is in the answer only when the question asks for it
AVERAGE_WORDS = (" average ", " both rates ", " two rates ", " each rate ")


def _words(question):
    return " " + re.sub(r"[^a-z0-9$]+", " ", (question or "").lower()) + " "


def _asked(question):
    """The measures the question asks for: "price", "co2" (tons at the average rate), "co2m" (tons at the marginal rate). A question that
    names neither dollars nor CO2 gets dollars and the average rate; one that asks for the marginal rate gets it, and the average rate
    beside it only when it asks for the average or for both rates."""
    w = _words(question)
    out = [m for m, keys in (("price", USD_WORDS), ("co2", CO2_WORDS)) if any(k in w for k in keys)] or ["price", "co2"]
    if rm.asked(question):
        if "co2" in out and not any(k in w for k in AVERAGE_WORDS):
            out.remove("co2")
        out.append("co2m")
    return out


def _mw(question):
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*(?:-\s*)?(mw|megawatts?|gw|gigawatts?)\b", (question or "").lower())
    if not m:
        return 1.0, False
    v = float(m.group(1).replace(",", ""))
    return (v * 1000 if m.group(2).startswith("g") else v), True


def _grids(question):
    w = _words(question)
    named = [g for g, keys in NAMED.items() if any(f" {k} " in w for k in keys)]
    return named or list(NAMED)


def _hub_rows(grid, market, node, in_dir, lo=None, hi=None, cols=("ts_utc", "value", "retrieved_at")):
    """One hub's day-ahead rows: the history first, the daily table only where the history lacks the hour."""
    def keep(c):
        k = (c["market"] == market) & (c["node"] == node)
        if lo is not None:
            k = k & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi)
        return k
    hist = "ercot_all_hub_prices_history" if grid == "ERCOT" else "iso_hub_prices_history"
    use = ["ts_utc", "value", "market", "node", "retrieved_at"]
    got = [read_table(hist, in_dir, usecols=use, keep=keep)[list(cols)].assign(table=hist),
           read_table("iso_dam_hub_prices", in_dir, usecols=use, keep=keep)[list(cols)].assign(table="iso_dam_hub_prices")]
    d = pd.concat(got).drop_duplicates("ts_utc", keep="first")
    return d[d["ts_utc"].str.endswith(":00:00Z")]


def _prices(grid, in_dir, a, b):
    """({hour: the grid's day-ahead price, the plain mean of its hubs}, the newest read of the rows by table, hub-hours by table)."""
    lo, hi = a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ")
    per_hub, reads, counts = [], {}, {}
    for market, node in HUBS[grid]:
        d = _hub_rows(grid, market, node, in_dir, lo, hi)
        for t, g in d.groupby("table"):
            reads[t] = max(reads.get(t, ""), g["retrieved_at"].max())
            counts[t] = counts.get(t, 0) + len(g)
        per_hub.append(d.set_index("ts_utc")["value"].astype(float))
    p = pd.concat(per_hub, axis=1).dropna()      # an hour every hub of the grid holds
    return p.mean(axis=1), reads, counts


def _rate_rows(grid, in_dir, lo=None, hi=None):
    def keep(c):
        k = (c["entity"] == BA[grid]) & (c["variable"] == CI_VARIABLE) & (c["value"] != "")
        if lo is not None:
            k = k & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi)
        return k
    return read_table(CI_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"], keep=keep).drop_duplicates("ts_utc", keep="last")


def _rates(grid, in_dir, a, b):
    d = _rate_rows(grid, in_dir, a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return d.set_index("ts_utc")["value"].astype(float), (d["retrieved_at"].max() if len(d) else "")


def _period(question, in_dir, grids, asked):
    """(start, end, words): a calendar year named, else the twelve whole months to the latest whole month every series asked for holds."""
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, or the last twelve whole months")
    if years:
        a = pd.Timestamp(f"{years[0]}-01-01", tz="UTC")
        return a, a + pd.DateOffset(years=1), f"in {years[0]}"
    last = []
    for g in grids:
        if "co2" in asked or asked == ["co2m"]:      # the marginal rate alone has no latest hour of its own: the average series bounds the months
            d = _rate_rows(g, in_dir)
            if d.empty:
                raise NoData(f"no hourly CO2 rate is held for {g} ({BA[g]})")
            last.append(d["ts_utc"].max())
        if "price" in asked:
            for market, node in HUBS[g]:
                d = _hub_rows(g, market, node, in_dir, cols=("ts_utc",))
                if d.empty:
                    raise NoData(f"no day-ahead price is held for {node}")
                last.append(d["ts_utc"].max())
    newest = pd.Timestamp(min(last))      # the newest hour every series asked for holds
    end = (newest + pd.Timedelta(hours=1)).to_period("M").to_timestamp().tz_localize("UTC")      # the start of the month after the last whole one
    a = end - pd.DateOffset(months=12)
    return a, end, f"in the twelve months from {a.strftime('%Y-%m')} to {(end - pd.Timedelta(days=1)).strftime('%Y-%m')}"


def compute(in_dir=None, question=None):
    w = _words(question)
    span = SPAN_NOT_READ.search(w)
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, or the last twelve whole months")
    # chain 910 (session 23017, the third twenty's k10): "real-time energy" was given day-ahead dollars
    rt = re.search(r" (real time|realtime|rtm|rt|spot|15 minute|five minute|5 minute) ", " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " ")
    if rt:
        raise NoData(f"the question asks for {rt.group(1)} prices; this answer prices the load at each grid's day-ahead hourly prices and reads no "
                     "real-time price")
    mw, stated = _mw(question)
    grids = _grids(question)
    asked = _asked(question)
    # session 23027: the marginal rate (the twenty's n03 refused it by name until the table was read here). A grid with no AVERT region held
    # is left out by name; the table is opened before any large table, so that a machine without it refuses at once and names it
    no_marginal = []
    if "co2m" in asked:
        no_marginal = [g for g in grids if g not in rm.REGION]
        grids = [g for g in grids if g in rm.REGION]
        if not grids:
            raise NoData(rm.not_held(", ".join(no_marginal)))
        for g in grids:
            rm.profile(g, in_dir)
    limited = [m for m in asked if m != "co2m"]      # the measures an hour can lack: the marginal profile holds every hour
    what = HELD_WORDS["both" if len(limited) == 2 else limited[0]] if limited else "an hourly CO2 rate"
    a, b, words = _period(question, in_dir, grids, asked)
    total = int((b - a) / pd.Timedelta(hours=1))
    every = pd.Index(pd.date_range(a, b - pd.Timedelta(hours=1), freq="h").strftime("%Y-%m-%dT%H:%M:%SZ"))
    held, left = {}, []
    for g in grids:
        price, preads, pcounts = _prices(g, in_dir, a, b) if "price" in asked else (None, {}, {})
        rate, cread = _rates(g, in_dir, a, b) if "co2" in asked else (None, "")
        own = (every if price is None and rate is None else price.index if rate is None else rate.index if price is None
               else price.index.intersection(rate.index))
        if len(own) < FLOOR * total:
            left.append({"grid": g, "hours_price": None if price is None else int(len(price)), "hours_rate": None if rate is None else int(len(rate)),
                         "hours_held": int(len(own)), "hours_period": total})
            continue
        held[g] = (price, rate, preads, pcounts, cread, own)
    if not held:
        raise NoData(f"no grid named holds {what} in at least 95 percent of the hours {words}: "
                     + "; ".join(f"{x['grid']} {x['hours_held']:,} of {x['hours_period']:,} hours" for x in left))
    joint = None
    for g, v in held.items():
        joint = v[5] if joint is None else joint.intersection(v[5])
    if len(joint) < FLOOR * total:
        raise NoData(f"the grids named hold {what} together in {len(joint):,} of the {total:,} hours {words}, under 95 percent")
    joint = sorted(joint)
    months = pd.Series([h[:7] for h in joint], index=joint)
    rows = []
    for g, (price, rate, preads, pcounts, cread, _own) in held.items():
        ptable = "ercot_all_hub_prices_history" if g == "ERCOT" else "iso_hub_prices_history"
        marginal, mread = rm.rates(g, joint, in_dir) if "co2m" in asked else (None, "")
        for m, hrs in months.groupby(months).groups.items():
            hrs = list(hrs)
            in_month = pd.Period(m, "M").days_in_month * 24
            if price is not None:
                rows.append({"grid": g, "measure": "price", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(price.loc[hrs].sum()), 4), "unit": "USD per MWh summed over the hours", "table": ptable,
                             "tables": "; ".join(f"{t} {n} hub-hours" for t, n in sorted(pcounts.items())), "read": preads.get(ptable) or max(preads.values())})
            if rate is not None:
                rows.append({"grid": g, "measure": "co2", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(rate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours", "table": CI_TABLE,
                             "tables": f"{CI_TABLE} {BA[g]} {CI_VARIABLE}", "read": cread})
            if marginal is not None:
                rows.append({"grid": g, "measure": "co2_marginal", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(marginal.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours (the marginal rate)",
                             "table": rm.TABLE, "tables": f"{rm.TABLE} {rm.REGION[g]} {rm.VARIABLE}", "read": mread})
    for x in left:      # a grid named and not kept: its counts, so that the card can say why (no figure of it is in the CSV)
        rows.append({"grid": x["grid"], "measure": "left out", "month": "", "mw": mw, "hours": x["hours_held"], "hours_in_month": x["hours_period"], "sum": "",
                     "unit": f"hours with a price {x['hours_price']}; with a rate {x['hours_rate']}; with what is asked {x['hours_held']}; in the period {x['hours_period']}",
                     "table": CI_TABLE if "co2" in asked else "iso_hub_prices_history", "tables": "", "read": ""})
    for g in no_marginal:      # a grid named with no marginal rate held: named in the CSV too, with no figure
        rows.append({"grid": g, "measure": "left out", "month": "", "mw": mw, "hours": 0, "hours_in_month": total, "sum": "",
                     "unit": "no marginal CO2 rate is held for this grid (EPA AVERT's hourly table holds Texas and California only)",
                     "table": rm.TABLE, "tables": "", "read": ""})
    co2_words = {("co2",): "how much CO2 did it carry at each grid's average hourly rate",
                 ("co2m",): "how much CO2 did it carry at EPA AVERT's marginal rate",
                 ("co2", "co2m"): "how much CO2 did it carry at each grid's average hourly rate and at EPA AVERT's marginal rate"}
    carbon = tuple(m for m in asked if m != "price")
    thing = ("What did a flat {mw} MW load pay for day-ahead energy" + (", and " + co2_words[carbon] if carbon else "")) if "price" in asked else \
        ("H" + co2_words[carbon][1:]).replace("did it carry", "did a flat {mw} MW load carry")
    asks = (thing.format(mw=fmt(mw, 0)) + f", {words}, on {', '.join(held)}?" + ("" if stated else " (No size was named: the figures are for 1 MW.)")
            + "".join(f" ({x['grid']} was named and is left out: it holds {what} in under 95 percent of the hours.)" for x in left)
            + "".join(f" ({g} was named and is left out: no marginal rate is held for it.)" for g in no_marginal))
    priced = [t for t in TABLES if t not in (CI_TABLE, rm.TABLE)]
    used = [t for t in TABLES if (t == CI_TABLE and "co2" in asked) or (t == rm.TABLE and "co2m" in asked)
            or (t in priced and "price" in asked and (t != "ercot_all_hub_prices_history" or "ERCOT" in held)
                and (t != "iso_hub_prices_history" or set(held) - {"ERCOT"}))]
    return rows, {"tables": [table_line(t, in_dir) for t in used], "asks": asks, "words": words, "first": joint[0], "last": joint[-1],
                  "hours_period": total, "left": left, "no_marginal": no_marginal, "stated": stated, "asked": asked, "what": what}


MEASURES = ("price", "co2", "co2_marginal")


def numbers(rows):
    kept = sorted({r["grid"] for r in rows if r["measure"] in MEASURES})
    mw = float(rows[0]["mw"])
    n = {"mw": mw, "grids": len(kept)}
    usd, t, tm = {}, {}, {}
    for g in kept:
        k = g.lower()
        p = [r for r in rows if r["grid"] == g and r["measure"] == "price"]
        c = [r for r in rows if r["grid"] == g and r["measure"] == "co2"]
        m = [r for r in rows if r["grid"] == g and r["measure"] == "co2_marginal"]
        h = sum(int(r["hours"]) for r in (p or c or m))
        n["hours"] = h
        n["hours_period"] = sum(int(r["hours_in_month"]) for r in (p or c or m))
        if p:
            sp = sum(float(r["sum"]) for r in p)
            usd[g] = n[f"{k}_usd"] = round(mw * sp, 2)
            n[f"{k}_usd_mwh"] = round(sp / h, 4)
        if c:
            sc = sum(float(r["sum"]) for r in c)
            t[g] = n[f"{k}_t"] = round(mw * sc / 1000, 3)
            n[f"{k}_kg_mwh"] = round(sc / h, 4)
        if m:      # session 23027: the same hours at EPA AVERT's marginal rate
            sm = sum(float(r["sum"]) for r in m)
            tm[g] = n[f"{k}_t_marginal"] = round(mw * sm / 1000, 3)
            n[f"{k}_kg_mwh_marginal"] = round(sm / h, 4)
            if c:
                n[f"{k}_marginal_over_average"] = round(sm / sc, 4)
    n["mwh"] = round(mw * n["hours"], 3)
    if len(kept) > 1 and usd:
        n["lowest_cost_grid"], n["highest_cost_grid"] = min(usd, key=usd.get), max(usd, key=usd.get)
        n["usd_apart"] = round(max(usd.values()) - min(usd.values()), 2)
    if len(kept) > 1 and t:
        n["lowest_co2_grid"], n["highest_co2_grid"] = min(t, key=t.get), max(t, key=t.get)
        n["t_apart"] = round(max(t.values()) - min(t.values()), 3)
    if len(kept) > 1 and tm:
        n["lowest_co2_marginal_grid"], n["highest_co2_marginal_grid"] = min(tm, key=tm.get), max(tm, key=tm.get)
        n["t_apart_marginal"] = round(max(tm.values()) - min(tm.values()), 3)
    return n


def _list(parts):
    parts = [x for x in parts if x]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def card(rows, meta, n):
    has_usd, has_t = any(r["measure"] == "price" for r in rows), any(r["measure"] == "co2" for r in rows)
    has_m = any(r["measure"] == "co2_marginal" for r in rows)      # session 23027: tons at the marginal rate
    kept = sorted({r["grid"] for r in rows if r["measure"] in MEASURES},
                  key=lambda g: n[g.lower() + ("_usd" if has_usd else "_t" if has_t else "_t_marginal")])
    mw = n["mw"]
    share = n["hours"] / meta["hours_period"] * 100
    limited = has_usd or has_t      # the marginal profile holds every hour: asked alone, the hours are the period's own
    over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours {'every grid compared' if len(kept) > 1 else 'it'} holds "
            f"({fmt(share, 1)}% of the period's {fmt(meta['hours_period'], 0)})") if limited else f"over the period's {fmt(n['hours'], 0)} hours"
    avg = " at the average rate" if has_m else ""

    def of(g, per=False):
        k = g.lower()
        if per:
            return _list([(f"USD {fmt(n[k + '_usd_mwh'], 2)}" if has_usd else ""), (f"{fmt(n[k + '_kg_mwh'], 1)} kg of CO2{avg}" if has_t else ""),
                          (f"{fmt(n[k + '_kg_mwh_marginal'], 1)} kg of CO2 at the marginal rate" if has_m else "")])
        return _list([(f"USD {fmt(n[k + '_usd'] / 1e6, 1)} million" if has_usd else ""), (f"{fmt(n[k + '_t'], 0)} t of CO2{avg}" if has_t else ""),
                      (f"{fmt(n[k + '_t_marginal'], 0)} t of CO2 at the marginal rate" if has_m else "")])
    # session 23017: the first sentence names the price whenever it gives dollars. Session 23027 (the fourth thirty's fc06): a grid named
    # and left out is named in the first sentence too, where before only the paragraph said so
    out_first = "".join(f". {x['grid']} was named and is left out: it holds {meta['what']} in {fmt(x['hours_held'], 0)} of the period's "
                        f"{fmt(x['hours_period'], 0)} hours"
                        + (f" (asked for dollars alone it is compared: {fmt(x['hours_price'], 0)} of those hours hold its price)"
                           if has_usd and has_t and (x.get("hours_price") or 0) >= FLOOR * x["hours_period"] else "") for x in meta["left"])
    out_first += "".join(f". {g} was named and is left out: no marginal rate is held for it" for g in meta.get("no_marginal", []))
    sub = (f"A flat {fmt(mw, 0)} MW load {meta['words']}" + (", at day-ahead prices" if has_usd else "") + ": "
           + "; ".join(f"{g} {of(g)}" for g in kept) + f", {over}" + out_first)
    per_words = _list([("day-ahead energy" if has_usd else ""), ("CO2 at the grid's average rate in each hour" if has_t else ""),
                       ("CO2 at EPA AVERT's marginal rate for the hour" if has_m else "")])
    why = (f"A flat load takes {fmt(mw, 0)} MW in every hour: {fmt(n['mwh'], 0)} MWh over those hours. Per MWh, {per_words}: "
           + "; ".join(f"{g} {of(g, True)}" for g in kept) + ". ")
    if len(kept) > 1 and has_usd:
        why += f"The lowest cost was on {n['lowest_cost_grid']} and the highest on {n['highest_cost_grid']}, USD {fmt(n['usd_apart'] / 1e6, 2)} million apart. "
    if len(kept) > 1 and has_t:
        why += f"The least CO2{avg} was on {n['lowest_co2_grid']} and the most on {n['highest_co2_grid']}, {fmt(n['t_apart'], 0)} t apart. "
    if len(kept) > 1 and has_m:
        why += (f"At the marginal rate the least CO2 was on {n['lowest_co2_marginal_grid']} and the most on {n['highest_co2_marginal_grid']}, "
                f"{fmt(n['t_apart_marginal'], 0)} t apart. ")
    if has_t and has_m:
        why += ("The tons at the marginal rate are " + _list([f"{fmt(n[g.lower() + '_marginal_over_average'], 2)} times those at the average rate on {g}"
                                                             for g in kept]) + ". ")
    if len(kept) > 1 and has_usd and has_t and n["lowest_cost_grid"] != n["lowest_co2_grid"]:
        why += "The grid with the lowest cost is not the grid with the least CO2. "
    for x in meta["left"]:
        why += (f"{x['grid']} was named and is not in it: it holds {meta['what']} in {fmt(x['hours_held'], 0)} of the period's "
                f"{fmt(x['hours_period'], 0)} hours, under 95 percent. ")
    for g in meta.get("no_marginal", []):
        why += f"{g} was named and is not in it: {rm.not_held(g)}. "
    first = "price" if has_usd else "co2" if has_t else "co2_marginal"
    lacking = sorted({r["month"] for r in rows if r["measure"] == first and int(r["hours"]) < 0.99 * int(r["hours_in_month"])})
    if lacking:
        why += "Months with under 99 percent of their hours in the comparison: " + ", ".join(lacking) + ". "
    if has_usd:
        why += ("The price is the day-ahead hourly price at each grid's main hubs (ERCOT's hub average; the plain mean of CAISO's SP15 and NP15; of SPP's "
                "North and South hubs). Energy only: no transmission, capacity, delivery or ancillary charge. ")
    if has_t:
        why += ("The rate is EIA-930's CO2 of the electricity consumed over demand, by balancing authority (carbon_intensity_hourly, intensity_demand). "
                "An average rate is not the marginal plant's: these tons are what the grid's average MWh carried in those hours, not what adding the load "
                "would add. ")
    if has_m:
        why += (f"The marginal rate of an hour is {rm.WORDS}. {rm.CAVEAT} A marginal rate reads what a small change in load adds; a load of "
                f"{fmt(mw, 0)} MW in every hour is not a small change, and what such a load would add over years is not in these figures. ")
    why += ("The figures are of the hours counted, not of the whole period; no missing hour is filled. NYISO, ISO-NE and MISO are held under a license "
            "the ERW does not have; PJM's prices are not in the warehouse.")
    series = []
    if has_usd:
        series.append({"name": "Day-ahead energy, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [round(n[g.lower() + "_usd_mwh"], 2) for g in kept]})
    if has_t:
        series.append({"name": "CO2 at the average rate, kg per MWh, divided by 10", "type": "bar", "unit": "10 kg/MWh",
                       "values": [round(n[g.lower() + "_kg_mwh"] / 10, 2) for g in kept]})
    if has_m:
        series.append({"name": "CO2 at the marginal rate, kg per MWh, divided by 10", "type": "bar", "unit": "10 kg/MWh",
                       "values": [round(n[g.lower() + "_kg_mwh_marginal"] / 10, 2) for g in kept]})
    chart = {"kind": "bars_free", "x": kept, "x_label": "Grid", "series": series,
             "y_left_label": " ; ".join(x for x in (("USD per MWh" if has_usd else ""), ("kg CO2 per MWh divided by 10" if has_t or has_m else "")) if x),
             "decimals": 2}
    lo, hi = kept[0], kept[-1]
    outs = []
    if has_usd:
        outs.append(callout("Day-ahead energy over the hours counted", lo, f"USD {fmt(n[lo.lower() + '_usd'] / 1e6, 2)} million", hi,
                            f"USD {fmt(n[hi.lower() + '_usd'] / 1e6, 2)} million", ""))
    if has_t:
        outs.append(callout("CO2 at the average hourly rate", lo, f"{fmt(n[lo.lower() + '_t'], 0)} t", hi, f"{fmt(n[hi.lower() + '_t'], 0)} t", ""))
    if has_m:
        outs.append(callout("CO2 at EPA AVERT's marginal rate", lo, f"{fmt(n[lo.lower() + '_t_marginal'], 0)} t", hi,
                            f"{fmt(n[hi.lower() + '_t_marginal'], 0)} t", ""))
    outs.append(callout("Hours counted", "of the period", fmt(meta["hours_period"], 0), "counted", fmt(n["hours"], 0), ""))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, flat_load_dollars_tons). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["price", "co2", "co2_marginal"])]
mw = float(d["mw"].iloc[0])
usd, t, tm = {}, {}, {}
for g, x in d.groupby("grid"):
    p, c, m = x[x["measure"] == "price"], x[x["measure"] == "co2"], x[x["measure"] == "co2_marginal"]
    h = int((p if len(p) else c if len(c) else m)["hours"].sum())
    k = g.lower()
    if len(p):
        usd[g] = mw * p["sum"].astype(float).sum()
        print("%%s_usd=%%.2f" %% (k, usd[g]))
        print("%%s_usd_mwh=%%.4f" %% (k, p["sum"].astype(float).sum() / h))
    if len(c):
        t[g] = mw * c["sum"].astype(float).sum() / 1000
        print("%%s_t=%%.3f" %% (k, t[g]))
        print("%%s_kg_mwh=%%.4f" %% (k, c["sum"].astype(float).sum() / h))
    if len(m):
        tm[g] = mw * m["sum"].astype(float).sum() / 1000
        print("%%s_t_marginal=%%.3f" %% (k, tm[g]))
        print("%%s_kg_mwh_marginal=%%.4f" %% (k, m["sum"].astype(float).sum() / h))
        if len(c):
            print("%%s_marginal_over_average=%%.4f" %% (k, m["sum"].astype(float).sum() / c["sum"].astype(float).sum()))
print("hours=%%d" %% h)
print("mwh=%%.3f" %% (mw * h))
if len(usd) > 1:
    print("usd_apart=%%.2f" %% (max(usd.values()) - min(usd.values())))
if len(t) > 1:
    print("t_apart=%%.3f" %% (max(t.values()) - min(t.values())))
if len(tm) > 1:
    print("t_apart_marginal=%%.3f" %% (max(tm.values()) - min(tm.values())))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, flat_load_dollars_tons: reproduces the card's numbers from its CSV",
        "* a measure the question did not ask for has no rows: its columns then print as missing",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        'keep if measure == "price" | measure == "co2" | measure == "co2_marginal"',
        "destring mw hours sum, replace force",
        'gen double usd = mw * sum if measure == "price"',
        'gen double t = mw * sum / 1000 if measure == "co2"',
        'gen double t_marginal = mw * sum / 1000 if measure == "co2_marginal"',
        "bysort grid measure: egen double h = total(hours)",
        "collapse (sum) usd t t_marginal (max) h (first) mw (count) n_usd = usd n_t = t n_tm = t_marginal, by(grid)",
        "replace usd = . if n_usd == 0",
        "replace t = . if n_t == 0",
        "replace t_marginal = . if n_tm == 0",
        "gen double usd_mwh = usd / (mw * h)",
        "gen double kg_mwh = t * 1000 / (mw * h)",
        "gen double kg_mwh_marginal = t_marginal * 1000 / (mw * h)",
        "gen double marginal_over_average = t_marginal / t",
        "format usd %15.2f",
        "format t t_marginal %15.3f",
        "list grid usd t t_marginal usd_mwh kg_mwh kg_mwh_marginal marginal_over_average h, noobs",
        "quietly summarize usd",
        'display "usd_apart=" %15.2f r(max) - r(min)',
        "quietly summarize t",
        'display "t_apart=" %15.3f r(max) - r(min)',
        "quietly summarize t_marginal",
        'display "t_apart_marginal=" %15.3f r(max) - r(min)',
        'display "hours=" h[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # refused by name in compute (SPAN_NOT_READ)
