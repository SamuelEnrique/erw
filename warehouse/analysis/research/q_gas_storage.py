"""Research answer: how much working gas is in US storage in the latest week, against a year before and the five-year average.

EIA's Weekly Natural Gas Storage Report, as the warehouse holds it (eia_gas_storage_weekly), gives working gas in
underground storage in the Lower 48 states (series NW2_EPG0_SWO_R48_BCF, billion cubic feet) for each report week. The
latest week held is compared with the same week one year before (364 days earlier, the same weekday) and with the plain
mean of the same week in each of the five years before it (364, 728, 1,092, 1,456 and 1,820 days earlier). A week the
table does not hold is not filled: the average then names the weeks it lacks and is not given. EIA's own five-year
average is computed by EIA and can differ slightly where report weeks shift between years.
"""

import os

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "gas_storage_week"
TITLE = "US GAS IN STORAGE, THIS WEEK AGAINST THE PAST"
ASKS = "How much working gas is in US storage in the latest week, against a year before and the five-year average?"
MATCH = [("gas",), ("storage", "stored", "inventor", "stocks")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"lower 48"}
COVERS = set()
TABLES = ["eia_gas_storage_weekly"]
ENTITY = "eia:NW2_EPG0_SWO_R48_BCF"
CSV_NAME = "erw_2026_research_gas_storage_week.csv"


def compute(in_dir=None):
    d = read_table("eia_gas_storage_weekly", in_dir, keep=lambda c: (c["entity"] == ENTITY) & (c["variable"] == "working_gas"))
    if d.empty:
        raise NoData("no Lower 48 working gas rows")
    d["day"] = d["ts_utc"].str[:10]
    by = {r["day"]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    last = max(by)
    t = pd.Timestamp(last)
    rows = [{"role": "latest", "week": last, "years_before": 0, "working_gas_bcf": by[last][0], "table": TABLES[0], "read": by[last][1]}]
    for k in range(1, 6):
        wk = (t - pd.Timedelta(days=364 * k)).strftime("%Y-%m-%d")
        v = by.get(wk)
        rows.append({"role": "same_week_before", "week": wk, "years_before": k, "working_gas_bcf": None if v is None else v[0],
                     "table": TABLES[0], "read": None if v is None else v[1]})
    for w in sorted(x for x in by if x > (t - pd.Timedelta(days=364 * 2)).strftime("%Y-%m-%d") and x != last):      # the chart's two years
        rows.append({"role": "chart", "week": w, "years_before": None, "working_gas_bcf": by[w][0], "table": TABLES[0], "read": by[w][1]})
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES]}


def numbers(rows):
    latest = next(r for r in rows if r["role"] == "latest")
    before = sorted((r for r in rows if r["role"] == "same_week_before"), key=lambda r: r["years_before"])
    out = {"latest_week": latest["week"], "latest_bcf": latest["working_gas_bcf"], "year_before_week": before[0]["week"],
           "year_before_bcf": before[0]["working_gas_bcf"]}
    a = out["year_before_bcf"]
    out["vs_year_before_bcf"] = round(out["latest_bcf"] - a, 3) if a is not None else None
    out["vs_year_before_pct"] = round((out["latest_bcf"] - a) / a * 100, 2) if a else None
    vals = [r["working_gas_bcf"] for r in before]
    out["five_year_avg_bcf"] = round(sum(vals) / 5, 3) if all(v is not None for v in vals) else None
    f = out["five_year_avg_bcf"]
    out["vs_five_year_bcf"] = round(out["latest_bcf"] - f, 3) if f is not None else None
    out["vs_five_year_pct"] = round((out["latest_bcf"] - f) / f * 100, 2) if f else None
    return out


def card(rows, meta, n):
    above = lambda x: "above" if x >= 0 else "below"      # noqa: E731
    sub = (f"Working gas in Lower 48 storage was {fmt(n['latest_bcf'], 0)} billion cubic feet in the week of {n['latest_week']}, "
           f"{fmt(abs(n['vs_year_before_pct']), 1)}% {above(n['vs_year_before_pct'])} a year before and "
           f"{fmt(abs(n['vs_five_year_pct']), 1)}% {above(n['vs_five_year_pct'])} the five-year average")
    why = (f"EIA's weekly storage report: {fmt(n['latest_bcf'], 0)} Bcf on {n['latest_week']}, {fmt(n['year_before_bcf'], 0)} Bcf on "
           f"{n['year_before_week']} ({fmt(n['vs_year_before_bcf'], 0)} Bcf), and a five-year average of {fmt(n['five_year_avg_bcf'], 0)} Bcf for "
           f"the same week of the five years before ({fmt(n['vs_five_year_bcf'], 0)} Bcf). The average is the plain mean of those five weeks "
           "as the table holds them; EIA computes its own, which can differ slightly.")
    ch = sorted([r for r in rows if r["role"] in ("chart", "latest")], key=lambda r: r["week"])
    ch = ch[::-1][::8][::-1]     # chain 840 (row BW1): every eighth week back from the latest, so the axis labels do not touch
    chart = {"kind": "bars_free", "x": [r["week"] for r in ch], "x_label": "Report week",
             "series": [{"name": "Working gas in Lower 48 storage, Bcf", "type": "line", "unit": "Bcf", "values": [r["working_gas_bcf"] for r in ch]}],
             "y_left_label": "billion cubic feet", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Working gas, the same week", n["year_before_week"], f"{fmt(n['year_before_bcf'], 0)} Bcf", n["latest_week"], f"{fmt(n['latest_bcf'], 0)} Bcf"),
                         callout("Against the five-year average", "five-year average", f"{fmt(n['five_year_avg_bcf'], 0)} Bcf", n["latest_week"],
                                 f"{fmt(n['vs_five_year_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, gas_storage_week). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
latest = d.loc[d["role"] == "latest", "working_gas_bcf"].iloc[0]
before = d[d["role"] == "same_week_before"].sort_values("years_before")
year = before["working_gas_bcf"].iloc[0]
avg = before["working_gas_bcf"].mean()
print("latest_bcf=%%.3f" %% latest)
print("year_before_bcf=%%.3f" %% year)
print("vs_year_before_pct=%%.2f" %% ((latest - year) / year * 100))
print("five_year_avg_bcf=%%.3f" %% avg)
print("vs_five_year_pct=%%.2f" %% ((latest - avg) / avg * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, gas_storage_week: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring working_gas_bcf years_before, replace force",
        'summarize working_gas_bcf if role == "latest"',
        "scalar latest = r(mean)",
        'summarize working_gas_bcf if role == "same_week_before" & years_before == 1',
        "scalar year = r(mean)",
        'summarize working_gas_bcf if role == "same_week_before"',
        "scalar avg5 = r(mean)",
        'display "latest_bcf=" %12.3f latest',
        'display "vs_year_before_pct=" %9.2f (latest - year) / year * 100',
        'display "five_year_avg_bcf=" %12.3f avg5',
        'display "vs_five_year_pct=" %9.2f (latest - avg5) / avg5 * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)
