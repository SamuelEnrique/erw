"""Research answer: how many metric tons of CO2 a grid's power plants emitted over a year, by fuel (EIA-930's hourly estimates).

Chain 910 (session 23132, the thirteenth thirty's od03, an early-stage investor's "How many million tons of CO2 did the power plants on
ERCOT's grid emit in all during 2025?", given no answer: the rate answer gives kilograms per MWh and leaves a plant aside). EIA's Hourly
Electric Grid Monitor estimates each balancing authority's CO2 each hour (eia930_all_emissions): CO2 Emissions Generated, from every
plant in the balancing authority, is its positive generation by fuel times EIA's emission factor for the fuel and the balancing
authority; it is EIA's estimate, not CO2 measured at a stack. The answer sums the hours of a calendar year on the UTC clock (the table
is written by whole UTC days, as the rate answer reads it), for ERCOT (ERCO), CAISO (CISO) and SPP (SWPP), the grids whose prices the
ERW publishes: the grids named, or the three when none is. A grid is answered when it holds at least 95 percent of the year's hours,
the floor the rate answer keeps (ERCOT holds 8,664 of the 8,760 hours of 2025); the hours not held are counted and named by their days,
and none is filled, so the sum is of the hours held and the year's whole total is higher by the CO2 of the hours not held. The split
by fuel (EIA's coal, natural gas, oil and other) is given when each fuel's hours are the hours of the total. Beside it, the CO2 of the
electricity consumed in the balancing authority (generated, plus imported, less exported), the figure the rate answer divides by
demand. No year named: the latest past year with a grid at the floor. Two years named are refused by name: it reads one year.
"""

import calendar
import datetime as dt
import os
import re

import pandas as pd

import ci_caution as cc
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "grid_co2_tons"
TITLE = "CO2 FROM EACH GRID'S POWER PLANTS OVER A YEAR"
ASKS = ("How many metric tons of CO2 did the power plants of ERCOT, CAISO or SPP emit over a calendar year, in all and by fuel (EIA-930's "
        "hourly estimates of the CO2 generated in each balancing authority)?")
EXAMPLE = "How many million tons of CO2 did the power plants on ERCOT's grid emit in all during 2025?"
MATCH = [("co2", "carbon dioxide", "carbon", "emission", " emit"),
         ("million tons", "million tonnes", "million metric tons", "tons of", "tonnes of", "metric tons", "how many tons", "how many tonnes",
          "how much co2", "how much carbon", " in all", " in total", "total co2", "total carbon", "total emission", "altogether"),
         ("grid", "ercot", "texas", "caiso", "california", "spp", "southwest power pool", "power plant", "power sector", "generat")]
AVOID = ("per mwh", "a mwh", "each mwh", "per megawatt", "per kwh", "kilogram", " kg ", "intensity", " rate", "cleanest", "dirtiest", "cleaner",
         "dirtier", "flat", " load", "data center", "datacenter", "batter", "storage", "curtail", "dollar", "usd", "cost", "price", "revenue",
         "earn", "allowance", "credit", "auction", "forecast", "per capita", "county", "vehicle", "state's", "states", "marginal", "avoided",
         "hour of the day", "by hour", "each hour", "which hour", "month")
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"emission"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["eia930_all_emissions"]
GRIDS = {"ERCOT": ("eia930:ERCO", ("ercot", "texas")), "CAISO": ("eia930:CISO", ("caiso", "california")),
         "SPP": ("eia930:SWPP", ("spp", "southwest power pool"))}
FUELS = (("co2_emissions_natural_gas", "natural gas"), ("co2_emissions_coal", "coal"), ("co2_emissions_oil", "oil"), ("co2_emissions_other", "other"))
VARS = ("co2_emissions_generated", "co2_emissions_consumed") + tuple(v for v, _ in FUELS)
FLOOR = 0.95
# ci_caution's APART (find C910-F9, session 23051): EIA's CO2 for California's gas plants stands apart from CAISO's own gas generation
# from 12 December 2023 to 15 December 2025 (UTC days), and this answer sums those rows; a CAISO card whose hours lie in that stretch says
# so. This answer is a fifth reader of the caution, beside the four ci_caution names
APART_FROM, APART_TO = "2023-12-12", "2025-12-15"
CSV_NAME = "erw_2026_research_grid_co2_tons.csv"


def _words(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "


def _grids(question):
    w = _words(question)
    named = [g for g, (_, keys) in GRIDS.items() if any(f" {k} " in w for k in keys)]
    return named or list(GRIDS)


def compute(in_dir=None, question=None):
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData(f"the question names {' and '.join(years)}; this answer reads one calendar year, asked one year at a time")
    grids = _grids(question)
    ents = {GRIDS[g][0]: g for g in grids}
    d = read_table("eia930_all_emissions", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: c["entity"].isin(list(ents)) & c["variable"].isin(VARS))
    if d.empty:
        raise NoData("no EIA-930 CO2 estimates are held for " + ", ".join(grids))
    d["year"] = d["ts_utc"].str[:4]
    d = d.drop_duplicates(["entity", "variable", "ts_utc"])
    gen = d[d["variable"] == "co2_emissions_generated"]
    held = gen.groupby(["entity", "year"])["ts_utc"].nunique().to_dict()

    def need(y):
        return (366 if calendar.isleap(int(y)) else 365) * 24
    if years:
        year, kind = years[0], "the year named"
    else:
        now = dt.datetime.now(dt.timezone.utc).year
        past = sorted({y for (e, y), c in held.items() if int(y) < now and c >= FLOOR * need(y)})
        if not past:
            raise NoData("no past year holds 95 percent of its hours for " + ", ".join(grids))
        year, kind = past[-1], "no year was named: the latest past year held"
    kept, short = [], []
    for e, g in ents.items():
        c = held.get((e, year), 0)
        (kept if c >= FLOOR * need(year) else short).append((g, c))
    if not kept:
        raise NoData("; ".join(f"{g} holds {c:,} of the {need(year):,} hours of {year}, under 95 percent" for g, c in short))
    rows, lacking = [], {}
    part = d[(d["year"] == year) & d["entity"].isin([GRIDS[g][0] for g, _ in kept])]
    wide = part.pivot_table(index=["entity", "ts_utc"], columns="variable", values="value", aggfunc="first")
    reads = part.groupby(["entity", "ts_utc"])["retrieved_at"].max()
    for (e, ts), r in wide.iterrows():
        if pd.isna(r.get("co2_emissions_generated")):
            continue
        row = {"grid": ents[e], "entity": e, "hour_utc": ts}
        for v in VARS:
            x = r.get(v)
            row[v.replace("co2_emissions_", "co2_") + "_t"] = "" if x is None or pd.isna(x) else float(x)
        row.update({"table": TABLES[0], "read": reads[(e, ts)]})
        rows.append(row)
    days = pd.date_range(f"{year}-01-01", f"{year}-12-31", freq="D").strftime("%Y-%m-%d")
    for g, _ in kept:
        per_day = {}
        for r in rows:
            if r["grid"] == g:
                per_day[r["hour_utc"][:10]] = per_day.get(r["hour_utc"][:10], 0) + 1
        lacking[g] = [x for x in days if per_day.get(x, 0) < 24]      # a day with an hour not held
    rows.sort(key=lambda r: (list(GRIDS).index(r["grid"]), r["hour_utc"]))
    words = " and ".join(g for g, _ in kept)
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "year": year, "kind": kind, "hours_in_year": need(year),
                  "grids": [g for g, _ in kept], "short": short, "lacking": lacking,
                  "asks": f"How many metric tons of CO2 did the power plants of {words} emit in {year}, in all and by fuel (EIA-930's estimates)? ({kind})"}


def numbers(rows):
    out = {}
    for g in [g for g in GRIDS if any(r["grid"] == g for r in rows)]:
        part = [r for r in rows if r["grid"] == g]
        out[f"{g}_hours"] = len(part)
        out[f"{g}_generated_t"] = round(sum(r["co2_generated_t"] for r in part), 4)
        cons = [r["co2_consumed_t"] for r in part if r["co2_consumed_t"] != ""]
        if len(cons) == len(part):
            out[f"{g}_consumed_t"] = round(sum(cons), 4)
        for v, _ in FUELS:
            k = v.replace("co2_emissions_", "co2_") + "_t"
            vals = [r[k] for r in part if r[k] != ""]
            if vals and len(vals) == len(part):
                out[f"{g}_{v.replace('co2_emissions_', '')}_t"] = round(sum(vals), 4)
    return out


def _mt(x):
    return fmt(x / 1e6, 1)


def _days(xs):
    if not xs:
        return ""
    shown = [pd.Timestamp(x).strftime("%d %B").lstrip("0") for x in xs[:6]]
    return ", ".join(shown) + (f" and {len(xs) - 6} other days" if len(xs) > 6 else "")


def card(rows, meta, n):
    year, total = meta["year"], meta["hours_in_year"]
    parts, why_parts = [], []
    for g in meta["grids"]:
        fuels = [(w, n[f"{g}_{v.replace('co2_emissions_', '')}_t"]) for v, w in FUELS if f"{g}_{v.replace('co2_emissions_', '')}_t" in n]
        fuels = [(w, x) for w, x in sorted(fuels, key=lambda t: -t[1]) if x > 0]
        split = (": " + ", ".join(f"{w} {_mt(x)} million" for w, x in fuels)) if fuels else ""
        hours = n[f"{g}_hours"]
        span = f"all {fmt(total, 0)} hours" if hours == total else f"the {fmt(hours, 0)} of {fmt(total, 0)} hours held"
        parts.append(f"{g}'s power plants emitted an estimated {_mt(n[f'{g}_generated_t'])} million metric tons of CO2 over {span}{split}")
        gap = "" if hours == total else (f" {g} lacks {fmt(total - hours, 0)} hours, on {_days(meta['lacking'][g])}; they are not filled, so its "
                                         "year's whole total is higher by their CO2.")
        cons = (f" The CO2 of the electricity consumed in {g} (generated, plus imported, less exported) was {_mt(n[f'{g}_consumed_t'])} million t."
                if f"{g}_consumed_t" in n else "")
        fewer = [(w, sum(1 for r in rows if r["grid"] == g and r[v.replace("co2_emissions_", "co2_") + "_t"] != "")) for v, w in FUELS
                 if f"{g}_{v.replace('co2_emissions_', '')}_t" not in n]
        fewer = [(w, c) for w, c in fewer if c]
        held_fewer = (f" Not split out for {g}, as EIA gives them in fewer hours than the total: "
                      + ", ".join(f"{w} ({fmt(c, 0)} hours)" for w, c in fewer) + "." if fewer else "")
        why_parts.append(gap + cons + held_fewer)
    sub = f"In {year}, " + "; ".join(parts)
    if "CAISO" in meta["grids"]:      # ci_caution's APART: the rows this answer sums for California's gas plants
        inside = sum(1 for r in rows if r["grid"] == "CAISO" and APART_FROM <= r["hour_utc"][:10] <= APART_TO)
        if inside:
            sub += ". CAISO's CO2 for its gas plants carries a caution, given below"
            why_parts.append(f" A caution on CAISO's CO2, of which California's gas plants give the most. {cc.APART} The cause is not known, and "
                             f"which rows are right is not settled. {fmt(inside, 0)} of the CAISO hours read here lie in that stretch; a CAISO total "
                             "from inside it is not comparable with one from outside it.")
    if meta["short"]:
        sub += ". Left out: " + "; ".join(f"{g}, which holds {c:,} of the {total:,} hours, under 95 percent" for g, c in meta["short"])
    why = ("EIA's Hourly Electric Grid Monitor (Form EIA-930), CO2 Emissions Generated in each balancing authority (ERCOT: ERCO, CAISO: CISO, "
           "SPP: SWPP): EIA's estimate, each hour's positive generation by fuel times its emission factor for the fuel, not CO2 measured at a "
           f"stack. The hours of {year} ({meta['kind']}) are summed on the UTC clock, as EIA writes them, in metric tons; a grid is answered when "
           "it holds 95 percent of the year's hours." + "".join(why_parts))
    months = sorted({r["hour_utc"][:7] for r in rows})
    chart = {"kind": "bars_free", "x": months, "x_label": f"Month of {year} (UTC)",
             "series": [{"name": f"{g}: CO2 generated, million metric tons", "type": "bar", "unit": "million t",
                         "values": [round(sum(r["co2_generated_t"] for r in rows if r["grid"] == g and r["hour_utc"][:7] == m) / 1e6, 3) for m in months]}
                        for g in meta["grids"]],
             "y_left_label": "million metric tons of CO2", "decimals": 2}
    g0 = meta["grids"][0]
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{g0}: CO2 from its power plants, EIA-930", year, f"{_mt(n[f'{g0}_generated_t'])} million t", "hours held",
                                 f"{fmt(n[f'{g0}_hours'], 0)} of {fmt(total, 0)}")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, grid_co2_tons). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
for g, p in d.groupby("grid"):
    print("%%s_hours=%%d" %% (g, len(p)))
    print("%%s_generated_t=%%.4f" %% (g, p["co2_generated_t"].sum()))
    for k in ("consumed", "natural_gas", "coal", "oil", "other"):
        c = "co2_%%s_t" %% k
        if c in p and p[c].notna().all():
            print("%%s_%%s_t=%%.4f" %% (g, k, p[c].sum()))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, grid_co2_tons: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring co2_generated_t co2_consumed_t co2_natural_gas_t co2_coal_t co2_oil_t co2_other_t, replace force",
        "collapse (count) hours=co2_generated_t (sum) co2_generated_t co2_consumed_t co2_natural_gas_t co2_coal_t co2_oil_t co2_other_t, by(grid)",
        "format co2_* %20.4f",
        "list, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
