"""Research answer: what a flat load of a stated size paid for day-ahead energy, and the CO2 it carried, grid against grid.

Chain 910 (14 December 2026, the thirty's b01 and b02). A flat load takes the same MW in every hour. On each public grid
(ERCOT, CAISO, SPP) its cost is the day-ahead hourly price at the grid's main hubs, as the flat-load card reads them
(flat_load_spread_grids: ERCOT's hub average HB_HUBAVG; the plain mean of CAISO's SP15 and NP15; of SPP's North and South
hubs), and its CO2 is that hour's energy at the balancing authority's average rate (carbon_intensity_hourly,
intensity_demand: EIA-930's CO2 of the electricity consumed over demand, kg per MWh; ERCO, CISO, SWPP), the rate the
decision record uses. The period is a calendar year named, or the twelve whole months to the latest whole month every
series holds, on the UTC clock. A grid is in the answer only when it holds a price and a rate in at least 95 percent of
the period's hours; one that does not is named with its count and left out. The grids kept are then compared over the same
hours, those every kept grid holds, and the count of those hours is on the card: the dollars and tons are of those hours,
not of the whole period, and no missing hour is filled. Day-ahead energy only: no transmission, capacity, delivery or
ancillary charge. The rate is the grid's average in the hour, not the marginal plant's, and a flat load added to a grid
would not change emissions by this amount. NYISO, ISO-NE and MISO are held under a license the ERW does not have and are
not read; PJM's prices are not in the warehouse.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "flat_load_dollars_tons"
TITLE = "A FLAT LOAD ON EACH GRID: DOLLARS AND TONS OF CO2"
ASKS = ("What did a flat load of a stated size pay for day-ahead energy, and how much CO2 did it carry at the grid's average hourly rate, "
        "on ERCOT, CAISO and SPP, over a year named or the last twelve whole months?")
EXAMPLE = "What would a flat 100 MW load have paid for day-ahead energy, and how many tons of CO2 would it have carried, in ERCOT against CAISO over the last twelve months?"
# " mw " with its spaces: engine.words pads every word, and "mwh" must not match (the flat-load card's own question says "USD per MWh")
# four groups: a question that also names ERCOT and day-ahead prices would otherwise go to the hub price answer (three groups), which
# covers one grid's hub and refuses the others as places it does not cover (the thirty's b01)
MATCH = [("flat", "baseload", "round-the-clock", "around the clock", "24/7", "constant load"), (" load",), (" mw ", "megawatt"),
         ("paid", " pay", "cost", " tons", "tonnes", "co2", "carbon", "dollar", "emission", " bill", "spend")]
AVOID = ("batter", "storage", "forecast", "marginal", "on-site", "onsite", "behind the meter", "gas turbine", "retail", "tariff", "delivered")
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"price", "cost", "pay", "load", "emission", "carbon intensit", "bill", "spend"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices", "carbon_intensity_hourly"]
READS = {"iso_hub_prices_history": ["CAISO", "SPP"], "iso_dam_hub_prices": ["CAISO", "ERCOT", "SPP"]}
HUBS = {"ERCOT": [("ercot_dam", "HB_HUBAVG")], "CAISO": [("caiso_dam", "TH_SP15_GEN-APND"), ("caiso_dam", "TH_NP15_GEN-APND")],
        "SPP": [("spp_dam", "SPPNORTH_HUB"), ("spp_dam", "SPPSOUTH_HUB")]}
BA = {"ERCOT": "eia930:ERCO", "CAISO": "eia930:CISO", "SPP": "eia930:SWPP"}
NAMED = {"ERCOT": ("ercot", "texas"), "CAISO": ("caiso", "california"), "SPP": ("spp", "southwest power pool")}
CI_TABLE, CI_VARIABLE = "carbon_intensity_hourly", "intensity_demand"
FLOOR = 0.95          # a grid is kept when it holds a price and a rate in this share of the period's hours
CSV_NAME = "erw_2026_research_flat_load_dollars_tons.csv"


def _mw(question):
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*(?:-\s*)?(mw|megawatts?|gw|gigawatts?)\b", (question or "").lower())
    if not m:
        return 1.0, False
    v = float(m.group(1).replace(",", ""))
    return (v * 1000 if m.group(2).startswith("g") else v), True


def _grids(question):
    w = " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " "
    named = [g for g, keys in NAMED.items() if any(f" {k} " in w for k in keys)]
    return named or list(NAMED)


def _prices(grid, in_dir, a, b):
    """{hour: the grid's day-ahead price, the plain mean of its hubs}, and the newest read of the rows, per table."""
    lo, hi = a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ")
    per_hub, reads, counts = [], {}, {}
    for market, node in HUBS[grid]:
        got = []
        if grid == "ERCOT":
            years = [str(y) for y in range(a.year - 1, b.year + 1)]
            d = read_table("ercot_all_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "year", "retrieved_at"],
                           keep=lambda c: (c["market"] == market) & (c["node"] == node) & c["year"].isin(years) & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
            got.append(d[["ts_utc", "value", "retrieved_at"]].assign(table="ercot_all_hub_prices_history"))
        else:
            d = read_table("iso_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "retrieved_at"],
                           keep=lambda c: (c["market"] == market) & (c["node"] == node) & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
            got.append(d[["ts_utc", "value", "retrieved_at"]].assign(table="iso_hub_prices_history"))
        d = read_table("iso_dam_hub_prices", in_dir, usecols=["ts_utc", "value", "market", "node", "retrieved_at"],
                       keep=lambda c: (c["market"] == market) & (c["node"] == node) & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
        got.append(d[["ts_utc", "value", "retrieved_at"]].assign(table="iso_dam_hub_prices"))
        d = pd.concat(got).drop_duplicates("ts_utc", keep="first")      # the history first; the daily table only where the history lacks the hour
        d = d[d["ts_utc"].str.endswith(":00:00Z")]
        for t, g in d.groupby("table"):
            reads[t] = max(reads.get(t, ""), g["retrieved_at"].max())
            counts[t] = counts.get(t, 0) + len(g)
        per_hub.append(d.set_index("ts_utc")["value"].astype(float))
    p = pd.concat(per_hub, axis=1).dropna()      # an hour every hub of the grid holds
    return p.mean(axis=1), reads, counts


def _rates(grid, in_dir, a, b):
    lo, hi = a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ")
    d = read_table(CI_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == BA[grid]) & (c["variable"] == CI_VARIABLE) & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
    d = d[d["value"] != ""].drop_duplicates("ts_utc", keep="last")
    return d.set_index("ts_utc")["value"].astype(float), (d["retrieved_at"].max() if len(d) else "")


def _period(question, in_dir, grids):
    """(start, end, words): a calendar year named, else the twelve whole months to the latest whole month every series holds."""
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, or the last twelve whole months")
    if years:
        a = pd.Timestamp(f"{years[0]}-01-01", tz="UTC")
        return a, a + pd.DateOffset(years=1), f"in {years[0]}"
    last = []
    for g in grids:
        d = read_table(CI_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value"],
                       keep=lambda c: (c["entity"] == BA[g]) & (c["variable"] == CI_VARIABLE) & (c["value"] != ""))
        if d.empty:
            raise NoData(f"no hourly CO2 rate is held for {g} ({BA[g]})")
        last.append(d["ts_utc"].max())
        for market, node in HUBS[g]:
            t = "ercot_all_hub_prices_history" if g == "ERCOT" else "iso_hub_prices_history"
            newest = ""
            for tab in (t, "iso_dam_hub_prices"):
                d = read_table(tab, in_dir, usecols=["ts_utc", "market", "node"], keep=lambda c: (c["market"] == market) & (c["node"] == node))
                if len(d):
                    newest = max(newest, d["ts_utc"].max())
            if not newest:
                raise NoData(f"no day-ahead price is held for {node}")
            last.append(newest)
    newest = pd.Timestamp(min(last))      # the newest hour every series holds
    end = (newest + pd.Timedelta(hours=1)).to_period("M").to_timestamp().tz_localize("UTC")      # the start of the month that hour's successor is in
    a = end - pd.DateOffset(months=12)
    return a, end, f"in the twelve months from {a.strftime('%Y-%m')} to {(end - pd.Timedelta(days=1)).strftime('%Y-%m')}"


def compute(in_dir=None, question=None):
    mw, stated = _mw(question)
    grids = _grids(question)
    a, b, words = _period(question, in_dir, grids)
    total = int((b - a) / pd.Timedelta(hours=1))
    held, left = {}, []
    for g in grids:
        price, preads, pcounts = _prices(g, in_dir, a, b)
        rate, cread = _rates(g, in_dir, a, b)
        own = price.index.intersection(rate.index)
        if len(own) < FLOOR * total:
            left.append({"grid": g, "hours_price": int(len(price)), "hours_rate": int(len(rate)), "hours_both": int(len(own)), "hours_period": total})
            continue
        held[g] = (price, rate, preads, pcounts, cread)
    if not held:
        raise NoData("no grid named holds a day-ahead price and an hourly CO2 rate in at least 95 percent of the hours " + words + ": "
                     + "; ".join(f"{x['grid']} {x['hours_both']:,} of {x['hours_period']:,} hours" for x in left))
    joint = None
    for g, (price, rate, *_rest) in held.items():
        own = price.index.intersection(rate.index)
        joint = own if joint is None else joint.intersection(own)
    if len(joint) < FLOOR * total:
        raise NoData(f"the grids named hold a price and a rate together in {len(joint):,} of the {total:,} hours {words}, under 95 percent")
    joint = sorted(joint)
    months = pd.Series([h[:7] for h in joint], index=joint)
    rows = []
    for g, (price, rate, preads, pcounts, cread) in held.items():
        ptable = "ercot_all_hub_prices_history" if g == "ERCOT" else "iso_hub_prices_history"
        for m, hrs in months.groupby(months).groups.items():
            hrs = list(hrs)
            in_month = pd.Period(m, "M").days_in_month * 24
            rows.append({"grid": g, "measure": "price", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                         "sum": round(float(price.loc[hrs].sum()), 4), "unit": "USD per MWh summed over the hours", "table": ptable,
                         "tables": "; ".join(f"{t} {n} hub-hours" for t, n in sorted(pcounts.items())), "read": preads.get(ptable) or max(preads.values())})
            rows.append({"grid": g, "measure": "co2", "month": m, "mw": mw, "hours": len(hrs), "hours_in_month": in_month,
                         "sum": round(float(rate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours", "table": CI_TABLE,
                         "tables": f"{CI_TABLE} {BA[g]} {CI_VARIABLE}", "read": cread})
    for x in left:      # a grid named and not kept: its counts, so that the card can say why (no figure of it is in the CSV)
        rows.append({"grid": x["grid"], "measure": "left out", "month": "", "mw": mw, "hours": x["hours_both"], "hours_in_month": x["hours_period"],
                     "sum": "", "unit": f"hours with a price {x['hours_price']}; with a rate {x['hours_rate']}; with both {x['hours_both']}; in the period {x['hours_period']}",
                     "table": CI_TABLE, "tables": "", "read": ""})
    asks = (f"What did a flat {fmt(mw, 0)} MW load pay for day-ahead energy, and how much CO2 did it carry at each grid's average hourly rate, "
            f"{words}, on {', '.join(held)}?" + ("" if stated else " (No size was named: the figures are for 1 MW.)")
            + "".join(f" ({x['grid']} was named and is left out: it holds a price and a rate in under 95 percent of the hours.)" for x in left))
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "asks": asks, "words": words, "first": joint[0], "last": joint[-1],
                  "hours_period": total, "left": left, "stated": stated}


def numbers(rows):
    kept = sorted({r["grid"] for r in rows if r["measure"] == "price"})
    mw = float(rows[0]["mw"])
    n = {"mw": mw, "grids": len(kept)}
    hours = None
    for g in kept:
        p = [r for r in rows if r["grid"] == g and r["measure"] == "price"]
        c = [r for r in rows if r["grid"] == g and r["measure"] == "co2"]
        h = sum(int(r["hours"]) for r in p)
        hours = h if hours is None else hours
        sp, sc = sum(float(r["sum"]) for r in p), sum(float(r["sum"]) for r in c)
        k = g.lower()
        n[f"{k}_usd"] = round(mw * sp, 2)
        n[f"{k}_t"] = round(mw * sc / 1000, 3)
        n[f"{k}_usd_mwh"] = round(sp / h, 4)
        n[f"{k}_kg_mwh"] = round(sc / h, 4)
    n["hours"] = hours
    n["hours_period"] = sum(int(r["hours_in_month"]) for r in rows if r["grid"] == kept[0] and r["measure"] == "price")
    n["mwh"] = round(mw * hours, 3)
    if len(kept) > 1:
        usd = {g: n[f"{g.lower()}_usd"] for g in kept}
        t = {g: n[f"{g.lower()}_t"] for g in kept}
        n["lowest_cost_grid"], n["highest_cost_grid"] = min(usd, key=usd.get), max(usd, key=usd.get)
        n["lowest_co2_grid"], n["highest_co2_grid"] = min(t, key=t.get), max(t, key=t.get)
        n["usd_apart"] = round(max(usd.values()) - min(usd.values()), 2)
        n["t_apart"] = round(max(t.values()) - min(t.values()), 3)
    return n


def card(rows, meta, n):
    kept = sorted({r["grid"] for r in rows if r["measure"] == "price"}, key=lambda g: n[f"{g.lower()}_usd"])
    mw = n["mw"]
    share = n["hours"] / meta["hours_period"] * 100
    over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours {'every grid compared' if len(kept) > 1 else 'it'} holds "
            f"({fmt(share, 1)}% of the period's {fmt(meta['hours_period'], 0)})")
    each = "; ".join(f"{g} USD {fmt(n[g.lower() + '_usd'] / 1e6, 1)} million and {fmt(n[g.lower() + '_t'], 0)} t of CO2" for g in kept)
    sub = f"A flat {fmt(mw, 0)} MW load {meta['words']}: {each}, {over}"
    per = "; ".join(f"{g} USD {fmt(n[g.lower() + '_usd_mwh'], 2)} and {fmt(n[g.lower() + '_kg_mwh'], 1)} kg" for g in kept)
    why = (f"A flat load takes {fmt(mw, 0)} MW in every hour: {fmt(n['mwh'], 0)} MWh over those hours. Per MWh, day-ahead energy and CO2 at the grid's average "
           f"rate in each hour: {per}. ")
    if len(kept) > 1:
        why += (f"The lowest cost was on {n['lowest_cost_grid']} and the highest on {n['highest_cost_grid']}, USD {fmt(n['usd_apart'] / 1e6, 2)} million apart; "
                f"the least CO2 was on {n['lowest_co2_grid']} and the most on {n['highest_co2_grid']}, {fmt(n['t_apart'], 0)} t apart. ")
        if n["lowest_cost_grid"] != n["lowest_co2_grid"]:
            why += "The grid with the lowest cost is not the grid with the least CO2. "
    for x in meta["left"]:
        why += (f"{x['grid']} was named and is not in it: it holds a price and a rate together in {fmt(x['hours_both'], 0)} of the period's "
                f"{fmt(x['hours_period'], 0)} hours, under 95 percent. ")
    lacking = sorted({r["month"] for r in rows if r["measure"] == "price" and int(r["hours"]) < 0.99 * int(r["hours_in_month"])})
    if lacking:
        why += "Months with under 99 percent of their hours in the comparison: " + ", ".join(lacking) + ". "
    why += ("The price is the day-ahead hourly price at each grid's main hubs (ERCOT's hub average; the plain mean of CAISO's SP15 and NP15; of SPP's North "
            "and South hubs); the rate is EIA-930's CO2 of the electricity consumed over demand, by balancing authority (carbon_intensity_hourly, "
            "intensity_demand). The dollars and tons are of the hours counted, not of the whole period; no missing hour is filled. Energy only: no "
            "transmission, capacity, delivery or ancillary charge. An average rate is not the marginal plant's: these tons are what the grid's average "
            "MWh carried in those hours, not what adding the load would add. NYISO, ISO-NE and MISO are held under a license the ERW does not have; "
            "PJM's prices are not in the warehouse.")
    chart = {"kind": "bars_free", "x": kept, "x_label": "Grid (day-ahead energy; average hourly CO2 rate)",
             "series": [{"name": "Day-ahead energy, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [round(n[g.lower() + "_usd_mwh"], 2) for g in kept]},
                        {"name": "CO2 at the average rate, kg per MWh, divided by 10", "type": "bar", "unit": "10 kg/MWh",
                         "values": [round(n[g.lower() + "_kg_mwh"] / 10, 2) for g in kept]}],
             "y_left_label": "USD per MWh; kg CO2 per MWh divided by 10", "decimals": 2}
    lo, hi = kept[0], kept[-1]
    outs = [callout("Day-ahead energy over the hours counted", lo, f"USD {fmt(n[lo.lower() + '_usd'] / 1e6, 2)} million", hi,
                    f"USD {fmt(n[hi.lower() + '_usd'] / 1e6, 2)} million", ""),
            callout("CO2 at the average hourly rate", lo, f"{fmt(n[lo.lower() + '_t'], 0)} t", hi, f"{fmt(n[hi.lower() + '_t'], 0)} t", ""),
            callout("Hours counted", "of the period", fmt(meta["hours_period"], 0), "counted", fmt(n["hours"], 0), "")]
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, flat_load_dollars_tons). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["price", "co2"])]
mw = float(d["mw"].iloc[0])
usd, t = {}, {}
for g, x in d.groupby("grid"):
    p, c = x[x["measure"] == "price"], x[x["measure"] == "co2"]
    h = int(p["hours"].sum())
    usd[g], t[g] = mw * p["sum"].astype(float).sum(), mw * c["sum"].astype(float).sum() / 1000
    k = g.lower()
    print("%%s_usd=%%.2f" %% (k, usd[g]))
    print("%%s_t=%%.3f" %% (k, t[g]))
    print("%%s_usd_mwh=%%.4f" %% (k, p["sum"].astype(float).sum() / h))
    print("%%s_kg_mwh=%%.4f" %% (k, c["sum"].astype(float).sum() / h))
print("hours=%%d" %% h)
print("mwh=%%.3f" %% (mw * h))
if len(usd) > 1:
    print("usd_apart=%%.2f" %% (max(usd.values()) - min(usd.values())))
    print("t_apart=%%.3f" %% (max(t.values()) - min(t.values())))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, flat_load_dollars_tons: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        'keep if measure == "price" | measure == "co2"',
        "destring mw hours sum, replace force",
        'gen double usd = mw * sum if measure == "price"',
        'gen double t = mw * sum / 1000 if measure == "co2"',
        'gen double h = hours if measure == "price"',
        "collapse (sum) usd t h (first) mw, by(grid)",
        "gen double usd_mwh = usd / (mw * h)",
        "gen double kg_mwh = t * 1000 / (mw * h)",
        "format usd %15.2f",
        "format t %15.3f",
        "list grid usd t usd_mwh kg_mwh h, noobs",
        "quietly summarize usd",
        'display "usd_apart=" %15.2f r(max) - r(min)',
        "quietly summarize t",
        'display "t_apart=" %15.3f r(max) - r(min)',
        'display "hours=" h[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)
