"""Research answer: how many US nuclear reactors were out of service, wholly or in part, on a named day.

Chain 840 (part D2, window 2's row BW20, w09). EIA's status of US nuclear outages by reactor (eia_nuclear_outages_generator_daily:
each reactor's capacity and the MW of it out, a day, EIA's estimates from the NRC's daily power reactor status reports).
A reactor counts as out wholly when its outage equals its capacity, in part when its outage is above zero and below it.
The day must be named with its year and held for every reactor EIA lists that day; nothing is filled.

Chain 840 (D2, window 2's row BW36): a question may name a plant (PLANTS: the words for each of the plants EIA lists, as
"Palisades" or "Diablo Canyon"); the card then leads with that plant's reactors, each out wholly, in part or running, and
the fleet's count follows. A word that is also a common word is taken only with a word of the plant beside it.
"""

import os
import re

from q_nuclear_outage_day import DAY_WORDS, MONTHS, PLANT_WORDS, PLANTS, named_day
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "nuclear_reactors_day"
TITLE = "US NUCLEAR REACTORS OUT OF SERVICE ON A DAY"
ASKS = "How many US nuclear reactors were out of service, wholly or in part, on a named day?"
MATCH = [("reactor",) + PLANT_WORDS, ("how many", "number of", "count", "which") + PLANT_WORDS,
         ("outage", "out of service", "offline", "off line", "down", "refuel", "shut"), tuple(MONTHS) + DAY_WORDS]      # chain 840 (BW70, BW71)


def plants_named(question):
    q = " " + re.sub(r"[^a-z0-9-]+", " ", (question or "").lower()) + " "
    return [name for ws, name in PLANTS if any(f" {w} " in q for w in ws)]
AVOID = ("average", "this year", "worst", "forecast", "license", "applica", "new reactor", "advanced")
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True
ANY_DAY = True
TABLES = ["eia_nuclear_outages_generator_daily"]
CSV_NAME = "erw_2026_research_nuclear_reactors_day.csv"


def compute(in_dir=None, question=None):
    day = named_day(question, in_dir, "eia_nuclear_outages_generator_daily")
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
    named = plants_named(question)
    rows = [{"reactor": v["node"], "entity": e, "day": want, "capacity_mw": v["capacity"][0], "outage_mw": v["outage"][0],
             "named": any(str(v["node"]).startswith(p + " ") or str(v["node"]).startswith(p + ",") for p in named),
             "state": "whole" if v["outage"][0] >= v["capacity"][0] > 0 else ("part" if v["outage"][0] > 0 else "running"),
             "table": TABLES[0], "read": max(v["capacity"][1], v["outage"][1])} for e, v in sorted(by.items(), key=lambda x: x[1]["node"])]
    for p in named:
        if not any(str(x["reactor"]).startswith(p) for x in rows):
            raise NoData(f"{p} is not among the reactors EIA lists on {want}")
    running_asked = bool(re.search(r"\b(running|no outage|in service|operating|online|on line|at full)\b", (question or "").lower())) and "out of service" not in (question or "").lower()
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "day": want, "named": named, "running_asked": running_asked,
                  "asks": (f"Were {' and '.join(named)}'s reactors out of service on {want}, and how many US nuclear reactors were?" if named else
                           f"How many US nuclear reactors were out of service on {want}?")}


def numbers(rows):
    out = {"reactors": len(rows), "out_whole": sum(r["state"] == "whole" for r in rows), "out_part": sum(r["state"] == "part" for r in rows),
           "running": sum(r["state"] == "running" for r in rows),      # chain 840 (the sixth twenty's h05)
           "outage_mw": round(sum(r["outage_mw"] for r in rows), 6), "capacity_mw": round(sum(r["capacity_mw"] for r in rows), 6)}
    nm = [r for r in rows if r.get("named")]
    if nm:
        out.update({"named_reactors": len(nm), "named_out": sum(r["state"] != "running" for r in nm),
                    "named_outage_mw": round(sum(r["outage_mw"] for r in nm), 6), "named_capacity_mw": round(sum(r["capacity_mw"] for r in nm), 6)})
    return out


def card(rows, meta, n):
    out = n["out_whole"] + n["out_part"]
    whole = [r["reactor"] for r in rows if r["state"] == "whole"]
    sub = (f"On {meta['day']}, {out} of the {n['reactors']} US nuclear reactors EIA lists were out of service: {n['out_whole']} wholly and "
           f"{n['out_part']} in part, {fmt(n['outage_mw'], 0)} MW of {fmt(n['capacity_mw'], 0)} in all")
    if meta.get("running_asked"):
        sub = (f"On {meta['day']}, {n['running']} of the {n['reactors']} US nuclear reactors EIA lists ran with no outage; {out} were out of service, "
               f"{n['out_whole']} wholly and {n['out_part']} in part, {fmt(n['outage_mw'], 0)} MW of {fmt(n['capacity_mw'], 0)} in all")
    nm = [r for r in rows if r.get("named")]
    if nm:
        say = {"whole": "out of service wholly", "part": "out of service in part", "running": "not out of service"}
        each = "; ".join(f"{r['reactor']} was {say[r['state']]} ({fmt(r['outage_mw'], 1)} MW out of {fmt(r['capacity_mw'], 1)})" for r in nm)
        sub = f"On {meta['day']}, {each}. Across the fleet, {out} of {n['reactors']} reactors were out, {fmt(n['outage_mw'], 0)} MW in all"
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
print("running=%%d" %% (~whole & ~part).sum())
print("outage_mw=%%.3f" %% d["outage_mw"].sum())
print("capacity_mw=%%.3f" %% d["capacity_mw"].sum())
nm = d[d["named"].astype(str) == "True"]
if len(nm):
    print("named_reactors=%%d" %% len(nm))
    print("named_out=%%d" %% (nm["outage_mw"] > 0).sum())
    print("named_outage_mw=%%.3f" %% nm["outage_mw"].sum())
    print("named_capacity_mw=%%.3f" %% nm["capacity_mw"].sum())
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


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How many US nuclear reactors were out of service, wholly or in part, on 1 November 2026?'
