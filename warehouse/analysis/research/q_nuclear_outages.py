"""Research answer: how much US nuclear capacity was out of service this year, on average and at the worst day.

EIA's daily status of US nuclear power plants, as the warehouse holds it (eia_nuclear_outages_daily), gives each day the
fleet's capacity (MW) and the capacity in outage (MW), planned and unplanned together. This year runs from 1 January to
the latest day the table holds; the same span of last year (the same days of the year) is set beside it. The average is
the plain mean of the daily outage over the days held; the worst day is the day of the largest outage. A day the table
does not hold is not filled, and the count of days used is written.
"""

import datetime
import os

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "nuclear_outage_year"
TITLE = "US NUCLEAR CAPACITY OUT OF SERVICE THIS YEAR"
ASKS = "How much US nuclear capacity was out of service this year, on average and on the worst day?"
MATCH = [("nuclear", "reactor"), ("outage", "out of service", "offline", "off line", "down", "refuel")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = set()
COVERS = set()
# chain 840: its span is this year; a question naming this year is still its question (a day or another year is not)
YEARS = {str(datetime.datetime.now(datetime.timezone.utc).year)}
TABLES = ["eia_nuclear_outages_daily"]
ENTITY = "eia_nuclear_outages:US"
CSV_NAME = "erw_2026_research_nuclear_outage_year.csv"


def compute(in_dir=None):
    d = read_table("eia_nuclear_outages_daily", in_dir, keep=lambda c: (c["entity"] == ENTITY) & c["variable"].isin(["capacity", "outage"]))
    if d.empty:
        raise NoData("no US nuclear outage rows")
    d["day"] = d["ts_utc"].str[:10]
    held = {}
    for _, r in d.iterrows():
        held.setdefault(r["day"], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    last = max(k for k, v in held.items() if "outage" in v and "capacity" in v)
    year = int(last[:4])
    rows = []
    for y in (year - 1, year):
        for day_ in sorted(k for k in held if k[:4] == str(y) and k[5:] <= last[5:]):
            v = held[day_]
            if "outage" in v and "capacity" in v:
                rows.append({"year": y, "day": day_, "capacity_mw": v["capacity"][0], "outage_mw": v["outage"][0],
                             "table": TABLES[0], "read": max(v["capacity"][1], v["outage"][1])})
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES]}


def numbers(rows):
    out = {}
    years = sorted({r["year"] for r in rows})
    for tag, y in (("prior", years[0]), ("this", years[-1])):
        part = [r for r in rows if r["year"] == y]
        worst = max(part, key=lambda r: r["outage_mw"])
        out[f"{tag}_year"] = y
        out[f"{tag}_days"] = len(part)
        out[f"{tag}_avg_outage_mw"] = round(sum(r["outage_mw"] for r in part) / len(part), 6)
        out[f"{tag}_avg_share_pct"] = round(sum(r["outage_mw"] for r in part) / sum(r["capacity_mw"] for r in part) * 100, 6)
        out[f"{tag}_worst_day"], out[f"{tag}_worst_mw"] = worst["day"], worst["outage_mw"]
        out[f"{tag}_worst_share_pct"] = round(worst["outage_mw"] / worst["capacity_mw"] * 100, 6)
    out["last_day"] = max(r["day"] for r in rows)
    return out


def card(rows, meta, n):
    sub = (f"From 1 January to {n['last_day']}, US nuclear capacity out of service averaged {fmt(n['this_avg_outage_mw'], 0)} MW "
           f"({fmt(n['this_avg_share_pct'], 1)}% of the fleet), against {fmt(n['prior_avg_outage_mw'], 0)} MW over the same days of {n['prior_year']}; "
           f"the worst day was {n['this_worst_day']}, {fmt(n['this_worst_mw'], 0)} MW")
    why = (f"EIA's daily nuclear outage report, capacity in outage (planned and unplanned) and fleet capacity, {n['this_days']} days of {n['this_year']} and "
           f"{n['prior_days']} of {n['prior_year']}: average {fmt(n['this_avg_outage_mw'], 0)} MW against {fmt(n['prior_avg_outage_mw'], 0)} MW; worst day "
           f"{n['this_worst_day']} at {fmt(n['this_worst_mw'], 0)} MW ({fmt(n['this_worst_share_pct'], 1)}%), against {n['prior_worst_day']} at "
           f"{fmt(n['prior_worst_mw'], 0)} MW. Refuelling outages come mostly in spring and autumn.")
    days = [r["day"][5:] for r in rows if r["year"] == n["this_year"]]
    # chain 840 (row BW1): every third week and the worst day, so the frozen card labels its axis without the labels touching
    days = sorted(set(days[::21]) | {str(n["this_worst_day"])[5:], days[-1]}) if days else days
    chart = {"kind": "bars_free", "x": days, "x_label": "Day of the year (month-day): every third week and the worst day",
             "series": [{"name": f"Nuclear capacity in outage, {y}, MW", "type": "line", "unit": "MW",
                         "values": [next((r["outage_mw"] for r in rows if r["year"] == y and r["day"][5:] == d_), None) for d_ in days]}
                        for y in (n["prior_year"], n["this_year"])],
             "y_left_label": "MW in outage", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Average capacity in outage", str(n["prior_year"]), f"{fmt(n['prior_avg_outage_mw'], 0)} MW", str(n["this_year"]), f"{fmt(n['this_avg_outage_mw'], 0)} MW"),
                         callout("Worst day", n["prior_worst_day"], f"{fmt(n['prior_worst_mw'], 0)} MW", n["this_worst_day"], f"{fmt(n['this_worst_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, nuclear_outage_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
years = sorted(d["year"].unique())
for tag, y in (("prior", years[0]), ("this", years[-1])):
    p = d[d["year"] == y]
    w = p.loc[p["outage_mw"].idxmax()]
    print("%%s_days=%%d" %% (tag, len(p)))
    print("%%s_avg_outage_mw=%%.3f" %% (tag, p["outage_mw"].mean()))
    print("%%s_avg_share_pct=%%.6f" %% (tag, p["outage_mw"].sum() / p["capacity_mw"].sum() * 100))
    print("%%s_worst_mw=%%.3f" %% (tag, w["outage_mw"]))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, nuclear_outage_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year capacity_mw outage_mw, replace force",
        "collapse (mean) avg_outage_mw=outage_mw (max) worst_mw=outage_mw (sum) out=outage_mw cap=capacity_mw (count) days=outage_mw, by(year)",
        "gen double avg_share_pct = out / cap * 100",
        "list year days avg_outage_mw avg_share_pct worst_mw, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW37 (7): the fleet's MW, not a plant
AVOID = tuple(globals().get("AVOID", ())) + ("which us nuclear plant", "which nuclear plant", "which plant", "which reactor", "most days", "longest")
