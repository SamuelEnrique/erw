"""Research answer: how many US nuclear reactors were out of service, wholly or in part, on a named day.

Chain 840 (part D2, window 2's row BW20, w09). EIA's status of US nuclear outages by reactor (eia_nuclear_outages_generator_daily:
each reactor's capacity and the MW of it out, a day, EIA's estimates from the NRC's daily power reactor status reports).
A reactor counts as out wholly when its outage equals its capacity, in part when its outage is above zero and below it.
The day must be named with its year and held for every reactor EIA lists that day; nothing is filled.
"""

import os

from q_nuclear_outage_day import MONTHS, named_day
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "nuclear_reactors_day"
TITLE = "US NUCLEAR REACTORS OUT OF SERVICE ON A DAY"
ASKS = "How many US nuclear reactors were out of service, wholly or in part, on a named day?"
MATCH = [("reactor",), ("how many", "number of", "count", "which"), ("outage", "out of service", "offline", "off line", "down", "refuel", "shut"),
         tuple(MONTHS)]
AVOID = ("average", "this year", "worst", "forecast", "license", "applica", "new reactor", "advanced")
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True
ANY_DAY = True
TABLES = ["eia_nuclear_outages_generator_daily"]
CSV_NAME = "erw_2026_research_nuclear_reactors_day.csv"


def compute(in_dir=None, question=None):
    day = named_day(question)
    want = day.strftime("%Y-%m-%d")
    d = read_table("eia_nuclear_outages_generator_daily", in_dir,
                   keep=lambda c: (c["ts_utc"].str[:10] == want) & c["variable"].isin(["capacity", "outage"]))
    if d.empty:
        raise NoData(f"the table holds no reactor rows for {want}")
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["entity"], {"node": r.get("node", "")})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    lacking = [e for e, v in by.items() if "capacity" not in v or "outage" not in v]
    if lacking:
        raise NoData(f"{len(lacking)} reactors lack their capacity or outage on {want}")
    rows = [{"reactor": v["node"], "entity": e, "day": want, "capacity_mw": v["capacity"][0], "outage_mw": v["outage"][0],
             "state": "whole" if v["outage"][0] >= v["capacity"][0] > 0 else ("part" if v["outage"][0] > 0 else "running"),
             "table": TABLES[0], "read": max(v["capacity"][1], v["outage"][1])} for e, v in sorted(by.items(), key=lambda x: x[1]["node"])]
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "day": want, "asks": f"How many US nuclear reactors were out of service on {want}?"}


def numbers(rows):
    return {"reactors": len(rows), "out_whole": sum(r["state"] == "whole" for r in rows), "out_part": sum(r["state"] == "part" for r in rows),
            "outage_mw": round(sum(r["outage_mw"] for r in rows), 3), "capacity_mw": round(sum(r["capacity_mw"] for r in rows), 3)}


def card(rows, meta, n):
    out = n["out_whole"] + n["out_part"]
    whole = [r["reactor"] for r in rows if r["state"] == "whole"]
    sub = (f"On {meta['day']}, {out} of the {n['reactors']} US nuclear reactors EIA lists were out of service: {n['out_whole']} wholly and "
           f"{n['out_part']} in part, {fmt(n['outage_mw'], 0)} MW of {fmt(n['capacity_mw'], 0)} in all")
    why = ("EIA's daily status of nuclear outages by reactor, from the NRC's power reactor status reports: a reactor is out wholly when the MW out equal its "
           "capacity, in part when they are above zero and below it. " + (f"Out wholly: {', '.join(whole[:12])}{' and others' if len(whole) > 12 else ''}." if whole else ""))
    part = sorted((r for r in rows if r["state"] != "running"), key=lambda r: -r["outage_mw"])[:15]
    chart = {"kind": "bars_free", "x": [r["reactor"] for r in part], "x_label": f"Reactor out of service on {meta['day']}, the largest outages",
             "series": [{"name": "MW out of service", "type": "bar", "unit": "MW", "values": [round(r["outage_mw"], 0) for r in part]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("US nuclear reactors out", meta["day"], f"{out} of {n['reactors']}", "wholly", str(n["out_whole"]))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, nuclear_reactors_day). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
whole = (d["outage_mw"] >= d["capacity_mw"]) & (d["capacity_mw"] > 0)
part = (d["outage_mw"] > 0) & ~whole
print("reactors=%%d" %% len(d))
print("out_whole=%%d" %% whole.sum())
print("out_part=%%d" %% part.sum())
print("outage_mw=%%.3f" %% d["outage_mw"].sum())
print("capacity_mw=%%.3f" %% d["capacity_mw"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, nuclear_reactors_day: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring outage_mw capacity_mw, replace force",
        "gen byte whole = outage_mw >= capacity_mw & capacity_mw > 0",
        "gen byte part = outage_mw > 0 & !whole",
        'display "reactors=" _N',
        "count if whole",
        "count if part",
    ])


SOURCE_PATH = os.path.abspath(__file__)
