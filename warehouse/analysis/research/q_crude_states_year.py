"""Research answer: which states produced the most crude oil in a year.

Chain 840 (part D2, window 2's row BW20, w10). The same table as crude_states_growth (eia_crude_production_state_monthly,
field production in thousand barrels a day, the states' MCRFP series, Alaska's total without its North Slope subtotal, the
federal offshore Gulf beside them but not a state). A year's figure for a state is the mean of its twelve months weighted
by their days, so it is the year's barrels over the year's days; a state lacking a month of the year is named and not
ranked. The year is the one named, else the latest year every state holds whole.
"""

import calendar
import os
import re

from q_crude_states import GULF, NAMES, STATE, US
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "crude_states_year"
TITLE = "WHERE US CRUDE OIL WAS PRODUCED IN A YEAR"
ASKS = "Which states produced the most crude oil in a year, in thousand barrels a day?"
MATCH = [("crude", "oil"), ("state", "states", "which", "where"), ("produc", "output", "pump"),
         ("most", "largest", "top", "biggest", "leading", "highest", "rank")]
AVOID = ("grew", "grow", "rose", "rise", "increase", "fell", "decline", "growth", "change", "refin", "consum", "import", "export", "reserve")
from engine_places import ALL_STATES  # noqa: E402
PLACES = ALL_STATES
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["eia_crude_production_state_monthly"]
CSV_NAME = "erw_2026_research_crude_states_year.csv"


ORDINALS = {"second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10}


def rank_asked(question):
    """chain 840 (BW36): the place in the ranking a question names ("the fifth largest", "5th biggest"), or None."""
    q = (question or "").lower()
    m = re.search(r"\b(second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\d{1,2}(?:st|nd|rd|th))[- ](?:largest|biggest|highest|top|leading|most)\b", q)
    if not m:
        return None
    k = ORDINALS.get(m.group(1)) or int(re.match(r"\d+", m.group(1)).group(0))
    if not 2 <= k <= 10:
        raise NoData("this answer names the ten largest producing states; a place outside them is not given")
    return k


def compute(in_dir=None, question=None):
    rank = rank_asked(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer ranks one")
    d = read_table("eia_crude_production_state_monthly", in_dir, keep=lambda c: c["variable"] == "field_production_per_day")
    if d.empty:
        raise NoData("no crude production rows")
    d["month"] = d["ts_utc"].str[:7]
    names = {e: NAMES.get(STATE.match(e).group(1), STATE.match(e).group(1)) for e in d["entity"].unique() if STATE.match(e)}
    names[GULF], names[US] = "Federal offshore Gulf", "United States"
    d = d[d["entity"].isin(names)]
    states = [e for e in names if e not in (GULF, US)]
    months = {e: set(d.loc[d["entity"] == e, "month"]) for e in names}
    if years:
        year = years[0]
    else:
        whole = [y for y in sorted({m[:4] for m in d["month"]}) if all({f"{y}-{k:02d}" for k in range(1, 13)} <= months[e] for e in states)]
        if not whole:
            raise NoData("no year is held whole for every state")
        year = whole[-1]
    need = {f"{year}-{k:02d}" for k in range(1, 13)}
    rows = []
    for e, nm in sorted(names.items(), key=lambda x: x[1]):
        g = d[(d["entity"] == e) & d["month"].isin(need)]
        for _, r in g.iterrows():
            rows.append({"area": nm, "kind": "us" if e == US else ("offshore" if e == GULF else "state"), "entity": e, "month": r["month"],
                         "days": calendar.monthrange(int(r["month"][:4]), int(r["month"][5:7]))[1], "kbbl_d": float(r["value"]),
                         "table": TABLES[0], "read": r["retrieved_at"]})
    whole_states = [e for e in states if need <= months[e]]
    if len(whole_states) < len(states) / 2:
        raise NoData(f"fewer than half the states hold every month of {year}")
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "year": year, "rank": rank,
                  "short": sorted(names[e] for e in states if not need <= months[e] and months[e] & need),
                  "asks": f"Which states produced the most crude oil in {year}, in thousand barrels a day over the year?"}


def year_means(rows):
    by = {}
    for r in rows:
        a = by.setdefault((r["area"], r["kind"]), [0.0, 0, 0])
        a[0] += r["kbbl_d"] * r["days"]
        a[1] += r["days"]
        a[2] += 1
    return {k: round(v[0] / v[1], 3) for k, v in by.items() if v[2] == 12}


def numbers(rows):
    m = year_means(rows)
    st = sorted(((a, v) for (a, k), v in m.items() if k == "state"), key=lambda x: (-x[1], x[0]))
    out = {"states_ranked": len(st), "us_kbbl_d": m.get(("United States", "us")), "gulf_kbbl_d": m.get(("Federal offshore Gulf", "offshore"))}
    for i, (a, v) in enumerate(st[:10], 1):      # chain 840 (BW36): ten, so that "the fifth largest" is answered
        out[f"state{i}"], out[f"state{i}_kbbl_d"] = a, v
    return out


def card(rows, meta, n):
    us = n["us_kbbl_d"]
    top = "; ".join(f"{n[f'state{i}']} {fmt(n[f'state{i}_kbbl_d'], 0)}" for i in (1, 2, 3) if f"state{i}" in n)
    k = meta.get("rank")
    word = {2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth"}
    if k and f"state{k}" not in n:
        raise NoData(f"fewer than {k} states are ranked for {meta['year']}")
    lead = (f"In {meta['year']}, the {word[k]} largest crude-producing state was {n[f'state{k}']}, {fmt(n[f'state{k}_kbbl_d'], 0)} thousand barrels a day, "
            f"after " + ", ".join(f"{n[f'state{i}']} {fmt(n[f'state{i}_kbbl_d'], 0)}" for i in range(1, k)) + ". ") if k else ""
    sub = (lead + (f"The three largest: {top} thousand barrels a day" if k else f"In {meta['year']}, the most crude oil came from {top} thousand barrels a day")
           + (f", of the United States' {fmt(us, 0)}; {n['state1']} alone {fmt(n['state1_kbbl_d'] / us * 100, 0)}%" if us else "")
           + (f"; the federal offshore Gulf, not a state, {fmt(n['gulf_kbbl_d'], 0)}" if n["gulf_kbbl_d"] else ""))
    why = ("EIA's monthly field production by state: each state's twelve months of the year weighted by their days, so the figure is the year's "
           "barrels over its days. " + (f"Not ranked, a month of the year missing: {', '.join(meta['short'])}. " if meta["short"] else "")
           + f"{n['states_ranked']} states ranked.")
    m = year_means(rows)
    st = sorted(((a, v) for (a, k), v in m.items() if k == "state"), key=lambda x: (-x[1], x[0]))[:10]
    chart = {"kind": "bars_free", "x": [a for a, _ in st], "x_label": f"State, the 10 largest in {meta['year']}",
             "series": [{"name": "Crude oil production, thousand barrels a day", "type": "bar", "unit": "kbbl/d", "values": [round(v, 0) for _, v in st]}],
             "y_left_label": "thousand barrels a day", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Crude oil production", meta["year"], f"{fmt(us, 0)} kbbl/d US" if us else "US not whole", n["state1"], f"{fmt(n['state1_kbbl_d'], 0)} kbbl/d")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, crude_states_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d["w"] = d["kbbl_d"] * d["days"]
g = d.groupby(["area", "kind"]).agg(w=("w", "sum"), days=("days", "sum"), n=("month", "count")).reset_index()
g = g[g["n"] == 12]
g["mean"] = (g["w"] / g["days"]).round(3)
s = g[g["kind"] == "state"].sort_values(["mean", "area"], ascending=[False, True])
print("states_ranked=%%d" %% len(s))
for i in range(min(10, len(s))):
    print("state%%d_kbbl_d=%%.3f" %% (i + 1, s["mean"].iloc[i]))
u = g[g["kind"] == "us"]
if len(u):
    print("us_kbbl_d=%%.3f" %% u["mean"].iloc[0])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, crude_states_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring kbbl_d days, replace force",
        "gen double w = kbbl_d * days",
        "gen byte one = 1",
        "collapse (sum) w days one, by(area kind)",
        "keep if one == 12",
        "gen double mean = w / days",
        'gsort kind -mean',
        'list area mean if kind == "state" in 1/3',
    ])


SOURCE_PATH = os.path.abspath(__file__)
