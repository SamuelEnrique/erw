"""Research answer: the US retail price of regular gasoline and of diesel in the latest week, against a year before.

Chain 840 (part D2, the twenty's o03 and o08; the sixty's c08 had been refused because the planner reads only the live
set). EIA's Gasoline and Diesel Fuel Update, as the warehouse holds it (eia_retail_fuel_prices): U.S. regular gasoline, all
formulations (series EMM_EPMR_PTE_NUS_DPG), and U.S. No. 2 diesel (EMD_EPD2D_PTE_NUS_DPG), dollars per gallon, each
Monday. The latest week held is set against the same week a year before (364 days earlier, the same weekday). A week not
held is not filled.
"""

import os

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "retail_fuel_week"
TITLE = "US PUMP PRICES, THIS WEEK AGAINST A YEAR BEFORE"
ASKS = "What did regular gasoline and diesel cost at the pump in the US in the latest week, against a year before?"
MATCH = [("gasoline", "diesel", "pump"), ("price", "cost", "pay")]
PLACES = set()
COVERS = {"price", "cost", "pay"}
TABLES = ["eia_retail_fuel_prices"]
FUELS = {"eia:EMM_EPMR_PTE_NUS_DPG": "regular gasoline", "eia:EMD_EPD2D_PTE_NUS_DPG": "diesel"}
CSV_NAME = "erw_2026_research_retail_fuel_week.csv"


def compute(in_dir=None):
    d = read_table("eia_retail_fuel_prices", in_dir, keep=lambda c: c["entity"].isin(list(FUELS)) & (c["variable"] == "retail_price"))
    if d.empty:
        raise NoData("no rows of US regular gasoline or diesel retail prices")
    d["day"] = d["ts_utc"].str[:10]
    rows = []
    for ent, fuel in FUELS.items():
        g = d[d["entity"] == ent]
        if g.empty:
            raise NoData(f"no rows of {fuel}")
        by = {r["day"]: (float(r["value"]), r["retrieved_at"]) for _, r in g.iterrows()}
        last = max(by)
        t = pd.Timestamp(last)
        wk = (t - pd.Timedelta(days=364)).strftime("%Y-%m-%d")
        rows.append({"role": "latest", "fuel": fuel, "week": last, "usd_per_gal": by[last][0], "table": TABLES[0], "read": by[last][1]})
        v = by.get(wk)
        rows.append({"role": "year_before", "fuel": fuel, "week": wk, "usd_per_gal": None if v is None else v[0], "table": TABLES[0],
                     "read": None if v is None else v[1]})
        for w in sorted(x for x in by if x > (t - pd.Timedelta(days=364 * 2)).strftime("%Y-%m-%d") and x != last):
            rows.append({"role": "chart", "fuel": fuel, "week": w, "usd_per_gal": by[w][0], "table": TABLES[0], "read": by[w][1]})
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES]}


def numbers(rows):
    out = {}
    for key, fuel in (("gasoline", "regular gasoline"), ("diesel", "diesel")):
        a = next(r for r in rows if r["role"] == "latest" and r["fuel"] == fuel)
        b = next(r for r in rows if r["role"] == "year_before" and r["fuel"] == fuel)
        out[f"{key}_week"], out[f"{key}_usd"] = a["week"], a["usd_per_gal"]
        out[f"{key}_year_before_week"], out[f"{key}_year_before_usd"] = b["week"], b["usd_per_gal"]
        out[f"{key}_change_usd"] = round(a["usd_per_gal"] - b["usd_per_gal"], 3) if b["usd_per_gal"] is not None else None
    return out


def card(rows, meta, n):
    if n["gasoline_change_usd"] is None or n["diesel_change_usd"] is None:
        raise NoData("the same week a year before is not held for both fuels")
    way = lambda x: "up" if x > 0 else "down" if x < 0 else "unchanged"    # noqa: E731
    sub = (f"In the week of {n['gasoline_week']}, regular gasoline cost USD {fmt(n['gasoline_usd'], 3)} a gallon at US pumps, {way(n['gasoline_change_usd'])} "
           f"USD {fmt(abs(n['gasoline_change_usd']), 3)} on a year before; diesel USD {fmt(n['diesel_usd'], 3)}, {way(n['diesel_change_usd'])} "
           f"USD {fmt(abs(n['diesel_change_usd']), 3)}")
    why = (f"EIA's weekly retail prices, all formulations, the US average: regular gasoline USD {fmt(n['gasoline_usd'], 3)} on {n['gasoline_week']} against "
           f"USD {fmt(n['gasoline_year_before_usd'], 3)} on {n['gasoline_year_before_week']}; No. 2 diesel USD {fmt(n['diesel_usd'], 3)} on {n['diesel_week']} "
           f"against USD {fmt(n['diesel_year_before_usd'], 3)} on {n['diesel_year_before_week']}. Prices include taxes, as EIA publishes them.")
    weeks = sorted({r["week"] for r in rows if r["role"] in ("chart", "latest") and r["fuel"] == "regular gasoline"})
    weeks = weeks[::-1][::8][::-1]     # every eighth week back from the latest, so the frozen card's axis labels do not touch (row BW1)
    val = {(r["fuel"], r["week"]): r["usd_per_gal"] for r in rows if r["role"] in ("chart", "latest")}
    chart = {"kind": "bars_free", "x": weeks, "x_label": "Week (every eighth)",
             "series": [{"name": f"US {f}, USD per gallon", "type": "line", "unit": "USD/gal", "values": [val.get((f, w)) for w in weeks]}
                        for f in ("regular gasoline", "diesel")],
             "y_left_label": "USD per gallon", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Regular gasoline", n["gasoline_year_before_week"], f"USD {fmt(n['gasoline_year_before_usd'], 3)}", n["gasoline_week"], f"USD {fmt(n['gasoline_usd'], 3)}", "per gallon"),
                         callout("Diesel", n["diesel_year_before_week"], f"USD {fmt(n['diesel_year_before_usd'], 3)}", n["diesel_week"], f"USD {fmt(n['diesel_usd'], 3)}", "per gallon")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, retail_fuel_week). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
for key, fuel in (("gasoline", "regular gasoline"), ("diesel", "diesel")):
    a = d.loc[(d["role"] == "latest") & (d["fuel"] == fuel), "usd_per_gal"].iloc[0]
    b = d.loc[(d["role"] == "year_before") & (d["fuel"] == fuel), "usd_per_gal"].iloc[0]
    print("%%s_usd=%%.3f" %% (key, a))
    print("%%s_year_before_usd=%%.3f" %% (key, b))
    print("%%s_change_usd=%%.3f" %% (key, a - b))
''' % CSV_NAME


def stata(nhead):
    lines = ["* ERW Research, retail_fuel_week: reproduces the card's numbers from its CSV", "clear all",
             f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
             "destring usd_per_gal, replace force"]
    for key, fuel in (("gasoline", "regular gasoline"), ("diesel", "diesel")):
        lines += [f'summarize usd_per_gal if role == "latest" & fuel == "{fuel}"', "scalar a = r(mean)",
                  f'summarize usd_per_gal if role == "year_before" & fuel == "{fuel}"', "scalar b = r(mean)",
                  f'display "{key}_usd=" %9.3f a', f'display "{key}_change_usd=" %9.3f a - b']
    return do_file(lines)


SOURCE_PATH = os.path.abspath(__file__)
