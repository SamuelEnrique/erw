"""Research answer: how much CO2 a MWh carried on a grid, on average, one grid against another.

Chain 910 (session 23031, the fourth thirty's fb05 and fd01). The first thing a buyer or an investor asks before any
dollar figure: how many kilograms of CO2 a MWh carries on ERCOT against CAISO (or SPP). The rate is the one the flat-load
answer reads and the decision record uses: carbon_intensity_hourly, intensity_demand (EIA-930's CO2 of the electricity
consumed over demand, kg per MWh, by balancing authority: ERCO, CISO, SWPP). The figure is the plain mean of the hours:
each hour counted once, which is what a load that takes the same MW in every hour carries per MWh; a mean weighted by
the grid's own demand would differ and is not given. The period is a calendar year named, or the twelve whole months to
the latest whole month the series hold, on the UTC clock. As in the flat-load answer, a grid is in the answer only when
it holds a rate in at least 95 percent of the period's hours (the series is held for 98.9 percent of 2025 in ERCOT and
98.4 in CAISO, so a 99 percent rule would refuse every grid's 2025), the grids kept are compared over the same hours,
those every kept grid holds, the count is on the card, and no missing hour is filled.

When the question asks for the marginal rate, the same hours are given at EPA AVERT's marginal rate too
(research_marginal.py), for ERCOT and CAISO; a grid with no marginal rate held is left out by name, and a machine
without the table refuses with the table's name. NYISO, ISO-NE, MISO and PJM are in EIA's table; the written answers
compare the three grids whose prices the ERW publishes, and a question that names another is refused by the engine.
"""

import os
import re

import pandas as pd

import q_flat_load_dollars_tons as flat
import research_marginal as rm
from research_common import NoData, callout, do_file, fmt, table_line

NAME = "grid_co2_rate"
TITLE = "CO2 PER MWH ON EACH GRID"
ASKS = ("How many kilograms of CO2 did a MWh carry on average on ERCOT, CAISO and SPP (the grid's average hourly rate, EIA-930), one grid against "
        "another, over a year named or the last twelve whole months (and at EPA AVERT's marginal rate on ERCOT and CAISO when that is asked for)?")
EXAMPLE = "How many kilograms of CO2 per MWh did ERCOT's grid emit on average in 2025, against CAISO's?"
# three groups; the flat-load answer has four and keeps every question that names a flat load and a size
MATCH = [("co2", "carbon", "emission", " emit"),
         ("per mwh", " a mwh ", "each mwh", "kilogram", " kg ", "intensity", "carbon rate", "co2 rate", "emission rate", "emissions rate", "how clean",
          "how dirty", "per megawatt hour", "per megawatt-hour"),
         ("grid", "ercot", "texas", "caiso", "california", "spp", "southwest power pool")]
AVOID = ("flat", " load", "batter", "storage", "allowance", "curtail", "plant", "generator", "solar farm", "wind farm", "gas turbine", "forecast",
         "per capita", "state's", "county", "vehicle", "retail", "tariff")
PLACES = set(flat.PLACES)
COVERS = {"emission", "carbon intensit"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = [flat.CI_TABLE, rm.TABLE]
CSV_NAME = "erw_2026_research_grid_co2_rate.csv"
FLOOR = flat.FLOOR
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # refused by name in compute (the flat-load answer's spans)
# session 23034 (the fifth thirty's ga05 and gd02, asked 13 minutes after this answer was written): "how many tons does a MWh of new solar
# displace" and "the cleanest hour of the day against the dirtiest" were each given the period's mean. Neither is this answer's figure
DISPLACED = re.compile(r"\b(displac\w*|avoid\w*|offset\w*|abat\w*|saves?|saved|saving)\b")
BY_HOUR = re.compile(r"\b(hours? of (?:the |a |an average |a typical )?day|time of day|(?:clean|dirti|green|low|high|bes|wors)\w* hours?|by hour|hour by hour|"
                     r"\d{1,2} ?(?:a m|p m|am|pm)|midnight|noon|midday|evenings?|nights?|overnight|mornings?|afternoons?|daytime|on peak|off peak|peak hours?|"
                     r"solar hours?|weekends?|weekdays?|daily)\b")


def compute(in_dir=None, question=None):
    w = flat._words(question)
    span = flat.SPAN_NOT_READ.search(w)
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, or the last twelve whole months")
    moved = DISPLACED.search(w)
    if moved:
        raise NoData(f"the question asks what is {moved.group(1)}; a grid's average rate is what its average MWh carried, not what one more MWh of "
                     "generation or one less of load takes off the grid, and the ERW holds no table of displaced CO2 by fuel or project")
    hour = BY_HOUR.search(w)
    if hour:
        raise NoData(f"the question asks for part of the day or the week ({hour.group(1)}); this answer gives the mean of every hour of the period, "
                     "not a rate by hour of the day")
    grids = flat._grids(question)
    marginal = rm.asked(question)
    average = not marginal or any(k in w for k in flat.AVERAGE_WORDS)
    no_marginal = []
    if marginal:
        no_marginal = [g for g in grids if g not in rm.REGION]
        grids = [g for g in grids if g in rm.REGION]
        if not grids:
            raise NoData(rm.not_held(", ".join(no_marginal)))
        for g in grids:      # before any large table: a machine without the table refuses at once and names it
            rm.profile(g, in_dir)
    a, b, words = flat._period(question, in_dir, grids, ["co2"])
    total = int((b - a) / pd.Timedelta(hours=1))
    every = pd.Index(pd.date_range(a, b - pd.Timedelta(hours=1), freq="h").strftime("%Y-%m-%dT%H:%M:%SZ"))
    held, left = {}, []
    for g in grids:
        rate, read = flat._rates(g, in_dir, a, b) if average else (None, "")
        own = every if rate is None else rate.index
        if len(own) < FLOOR * total:
            left.append({"grid": g, "hours_held": int(len(own)), "hours_period": total})
            continue
        held[g] = (rate, read, own)
    if not held:
        raise NoData(f"no grid named holds an hourly CO2 rate in at least 95 percent of the hours {words}: "
                     + "; ".join(f"{x['grid']} {x['hours_held']:,} of {x['hours_period']:,} hours" for x in left))
    joint = None
    for g, v in held.items():
        joint = v[2] if joint is None else joint.intersection(v[2])
    if len(joint) < FLOOR * total:
        raise NoData(f"the grids named hold an hourly CO2 rate together in {len(joint):,} of the {total:,} hours {words}, under 95 percent")
    joint = sorted(joint)
    months = pd.Series([h[:7] for h in joint], index=joint)
    rows = []
    for g, (rate, read, _own) in held.items():
        mrate, mread = rm.rates(g, joint, in_dir) if marginal else (None, "")
        for m, hrs in months.groupby(months).groups.items():
            hrs = list(hrs)
            in_month = pd.Period(m, "M").days_in_month * 24
            if rate is not None:
                rows.append({"grid": g, "measure": "average", "month": m, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(rate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours", "table": flat.CI_TABLE,
                             "tables": f"{flat.CI_TABLE} {flat.BA[g]} {flat.CI_VARIABLE}", "read": read})
            if mrate is not None:
                rows.append({"grid": g, "measure": "marginal", "month": m, "hours": len(hrs), "hours_in_month": in_month,
                             "sum": round(float(mrate.loc[hrs].sum()), 4), "unit": "kg CO2 per MWh summed over the hours (the marginal rate)",
                             "table": rm.TABLE, "tables": f"{rm.TABLE} {rm.REGION[g]} {rm.VARIABLE}", "read": mread})
    for x in left:
        rows.append({"grid": x["grid"], "measure": "left out", "month": "", "hours": x["hours_held"], "hours_in_month": x["hours_period"], "sum": "",
                     "unit": f"hours with a rate {x['hours_held']}; in the period {x['hours_period']}", "table": flat.CI_TABLE, "tables": "", "read": ""})
    for g in no_marginal:
        rows.append({"grid": g, "measure": "left out", "month": "", "hours": 0, "hours_in_month": total, "sum": "",
                     "unit": "no marginal CO2 rate is held for this grid (EPA AVERT's hourly table holds Texas and California only)",
                     "table": rm.TABLE, "tables": "", "read": ""})
    rate_words = ("at each grid's average hourly rate and at EPA AVERT's marginal rate" if average and marginal
                  else "at EPA AVERT's marginal rate" if marginal else "at each grid's average hourly rate")
    asks = (f"How many kilograms of CO2 did a MWh carry on average, {rate_words}, {words}, on {', '.join(held)}?"
            + "".join(f" ({x['grid']} was named and is left out: it holds an hourly CO2 rate in under 95 percent of the hours.)" for x in left)
            + "".join(f" ({g} was named and is left out: no marginal rate is held for it.)" for g in no_marginal))
    used = [t for t in TABLES if (t == flat.CI_TABLE and average) or (t == rm.TABLE and marginal)]
    return rows, {"tables": [table_line(t, in_dir) for t in used], "asks": asks, "words": words, "first": joint[0], "last": joint[-1],
                  "hours_period": total, "left": left, "no_marginal": no_marginal}


def numbers(rows):
    kept = sorted({r["grid"] for r in rows if r["measure"] in ("average", "marginal")})
    n = {"grids": len(kept)}
    avg, mar = {}, {}
    for g in kept:
        k = g.lower()
        a = [r for r in rows if r["grid"] == g and r["measure"] == "average"]
        m = [r for r in rows if r["grid"] == g and r["measure"] == "marginal"]
        h = sum(int(r["hours"]) for r in (a or m))
        n["hours"] = h
        n["hours_period"] = sum(int(r["hours_in_month"]) for r in (a or m))
        if a:
            avg[g] = n[f"{k}_kg_mwh"] = round(sum(float(r["sum"]) for r in a) / h, 4)
        if m:
            mar[g] = n[f"{k}_kg_mwh_marginal"] = round(sum(float(r["sum"]) for r in m) / h, 4)
        if a and m:
            n[f"{k}_marginal_over_average"] = round(sum(float(r["sum"]) for r in m) / sum(float(r["sum"]) for r in a), 4)
    if len(avg) > 1:
        n["lowest_grid"], n["highest_grid"] = min(avg, key=avg.get), max(avg, key=avg.get)
        n["kg_apart"] = round(max(avg.values()) - min(avg.values()), 4)
        n["highest_over_lowest"] = round(max(avg.values()) / min(avg.values()), 4)
    if len(mar) > 1:
        n["lowest_marginal_grid"], n["highest_marginal_grid"] = min(mar, key=mar.get), max(mar, key=mar.get)
        n["kg_apart_marginal"] = round(max(mar.values()) - min(mar.values()), 4)
    return n


def card(rows, meta, n):
    has_a, has_m = any(r["measure"] == "average" for r in rows), any(r["measure"] == "marginal" for r in rows)
    kept = sorted({r["grid"] for r in rows if r["measure"] in ("average", "marginal")},
                  key=lambda g: n[g.lower() + ("_kg_mwh" if has_a else "_kg_mwh_marginal")])
    share = n["hours"] / meta["hours_period"] * 100
    over = (f"over the {'same ' if len(kept) > 1 else ''}{fmt(n['hours'], 0)} hours {'every grid compared' if len(kept) > 1 else 'it'} holds "
            f"({fmt(share, 1)}% of the period's {fmt(meta['hours_period'], 0)})") if has_a else f"over the period's {fmt(n['hours'], 0)} hours"
    parts = []
    if has_a:
        parts.append("a MWh carried " + flat._list([f"{fmt(n[g.lower() + '_kg_mwh'], 1)} kg of CO2 on {g}" for g in kept])
                     + (" at the grid's average rate" if has_m else "")
                     + (f", {fmt(n['kg_apart'], 1)} kg apart" if len(kept) > 1 else ""))
    if has_m:
        parts.append(("and " if has_a else "a MWh carried ") + flat._list([f"{fmt(n[g.lower() + '_kg_mwh_marginal'], 1)} kg on {g}" for g in kept])
                     + " at EPA AVERT's marginal rate")
    out_first = "".join(f". {x['grid']} was named and is left out: it holds an hourly CO2 rate in {fmt(x['hours_held'], 0)} of the period's "
                        f"{fmt(x['hours_period'], 0)} hours" for x in meta["left"])
    out_first += "".join(f". {g} was named and is left out: no marginal rate is held for it" for g in meta.get("no_marginal", []))
    sub = f"On average {meta['words']}, " + ", ".join(parts) + f", {over}" + out_first
    why = "The figure is the plain mean of the hours counted: each hour once, which is what a load taking the same MW in every hour carries per MWh. "
    if has_a and len(kept) > 1:
        why += (f"The highest average rate was on {n['highest_grid']} and the lowest on {n['lowest_grid']}: {fmt(n['highest_over_lowest'], 2)} times as much "
                "CO2 per MWh. ")
    if has_a and has_m:
        why += ("The marginal rate is " + flat._list([f"{fmt(n[g.lower() + '_marginal_over_average'], 2)} times the average rate on {g}" for g in kept]) + ". ")
    if has_m and len(kept) > 1:
        why += (f"At the marginal rate the highest was on {n['highest_marginal_grid']} and the lowest on {n['lowest_marginal_grid']}, "
                f"{fmt(n['kg_apart_marginal'], 1)} kg apart. ")
    for x in meta["left"]:
        why += (f"{x['grid']} was named and is not in it: it holds an hourly CO2 rate in {fmt(x['hours_held'], 0)} of the period's "
                f"{fmt(x['hours_period'], 0)} hours, under 95 percent. ")
    for g in meta.get("no_marginal", []):
        why += f"{g} was named and is not in it: {rm.not_held(g)}. "
    first = "average" if has_a else "marginal"
    lacking = sorted({r["month"] for r in rows if r["measure"] == first and int(r["hours"]) < 0.99 * int(r["hours_in_month"])})
    if lacking:
        why += "Months with under 99 percent of their hours in the comparison: " + ", ".join(lacking) + ". "
    if has_a:
        why += ("The average rate is EIA-930's CO2 of the electricity consumed over demand, by balancing authority (carbon_intensity_hourly, "
                "intensity_demand: ERCO, CISO, SWPP). It is what the grid's average MWh carried in the hour, not what one more MWh of load would add, "
                "and a mean weighted by the grid's own demand would differ from this one. ")
    if has_m:
        why += f"The marginal rate of an hour is {rm.WORDS}. {rm.CAVEAT} "
    why += ("The figures are of the hours counted, not of the whole period; no missing hour is filled. The comparison is of ERCOT, CAISO and SPP, the "
            "three grids whose prices the ERW publishes.")
    series = []
    if has_a:
        series.append({"name": "Average rate, kg CO2 per MWh", "type": "bar", "unit": "kg/MWh", "values": [round(n[g.lower() + "_kg_mwh"], 1) for g in kept]})
    if has_m:
        series.append({"name": "EPA AVERT's marginal rate, kg CO2 per MWh", "type": "bar", "unit": "kg/MWh",
                       "values": [round(n[g.lower() + "_kg_mwh_marginal"], 1) for g in kept]})
    chart = {"kind": "bars_free", "x": kept, "x_label": "Grid", "series": series, "y_left_label": "kg CO2 per MWh", "decimals": 1}
    lo, hi = kept[0], kept[-1]
    outs = []
    if has_a:
        outs.append(callout("CO2 per MWh at the average hourly rate", lo, f"{fmt(n[lo.lower() + '_kg_mwh'], 1)} kg", hi, f"{fmt(n[hi.lower() + '_kg_mwh'], 1)} kg", ""))
    if has_m:
        outs.append(callout("CO2 per MWh at EPA AVERT's marginal rate", lo, f"{fmt(n[lo.lower() + '_kg_mwh_marginal'], 1)} kg", hi,
                            f"{fmt(n[hi.lower() + '_kg_mwh_marginal'], 1)} kg", ""))
    outs.append(callout("Hours counted", "of the period", fmt(meta["hours_period"], 0), "counted", fmt(n["hours"], 0), ""))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": outs}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, grid_co2_rate). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["measure"].isin(["average", "marginal"])]
avg, mar = {}, {}
for g, x in d.groupby("grid"):
    a, m = x[x["measure"] == "average"], x[x["measure"] == "marginal"]
    h = int((a if len(a) else m)["hours"].sum())
    k = g.lower()
    if len(a):
        avg[g] = a["sum"].astype(float).sum() / h
        print("%%s_kg_mwh=%%.4f" %% (k, avg[g]))
    if len(m):
        mar[g] = m["sum"].astype(float).sum() / h
        print("%%s_kg_mwh_marginal=%%.4f" %% (k, mar[g]))
    if len(a) and len(m):
        print("%%s_marginal_over_average=%%.4f" %% (k, m["sum"].astype(float).sum() / a["sum"].astype(float).sum()))
print("hours=%%d" %% h)
if len(avg) > 1:
    print("kg_apart=%%.4f" %% (round(max(avg.values()), 4) - round(min(avg.values()), 4)))
    print("highest_over_lowest=%%.4f" %% (round(max(avg.values()), 4) / round(min(avg.values()), 4)))
if len(mar) > 1:
    print("kg_apart_marginal=%%.4f" %% (round(max(mar.values()), 4) - round(min(mar.values()), 4)))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, grid_co2_rate: reproduces the card's numbers from its CSV",
        "* a rate the question did not ask for has no rows: its column then prints as missing",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        'keep if measure == "average" | measure == "marginal"',
        "destring hours sum, replace force",
        'gen double s_avg = sum if measure == "average"',
        'gen double s_mar = sum if measure == "marginal"',
        "bysort grid measure: egen double h = total(hours)",
        "collapse (sum) s_avg s_mar (max) h (count) n_avg = s_avg n_mar = s_mar, by(grid)",
        "gen double kg_mwh = s_avg / h if n_avg > 0",
        "gen double kg_mwh_marginal = s_mar / h if n_mar > 0",
        "gen double marginal_over_average = s_mar / s_avg if n_avg > 0 & n_mar > 0",
        "format kg_mwh kg_mwh_marginal marginal_over_average %12.4f",
        "list grid kg_mwh kg_mwh_marginal marginal_over_average h, noobs",
        "quietly summarize kg_mwh",
        'display "kg_apart=" %12.4f r(max) - r(min)',
        'display "highest_over_lowest=" %12.4f r(max) / r(min)',
        "quietly summarize kg_mwh_marginal",
        'display "kg_apart_marginal=" %12.4f r(max) - r(min)',
        'display "hours=" h[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)
