"""Research answer: which state's crude oil production grew most over the last year.

EIA's monthly crude oil production by state, as the warehouse holds it (eia_crude_production_state_monthly), gives field
production in thousand barrels a day (variable field_production_per_day) for each state, the federal offshore Gulf of
America, the PADDs and the US. The states are the series whose EIA code is MCRFP and a state's two letters (Alaska's
North Slope subtotal is left out, its total kept); the federal offshore Gulf is shown beside them but is not a state.
The latest month every state series holds is compared with the same month a year before; a state missing either month is
named and not ranked. The US total is EIA's own US series.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "crude_states_growth"
TITLE = "WHERE US CRUDE OUTPUT GREW MOST"
ASKS = "Which state's crude oil production grew most over the last year?"
MATCH = [("crude", "oil"), ("state", "states", "where", "which"), ("production", "output", "produc", "grew", "grow", "rose")]
from engine_places import ALL_STATES  # noqa: E402
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = ALL_STATES
COVERS = set()
TABLES = ["eia_crude_production_state_monthly"]
STATE = re.compile(r"^eia_crude_production:S([A-Z]{2}):M(?!ANFP)")      # Idaho's code is cut to "M" in the table; Alaska's North Slope (MANFP) is a subtotal
GULF, US = "eia_crude_production:R3FM:MCRFP3FM", "eia_crude_production:NUS:MCRFPUS"
CSV_NAME = "erw_2026_research_crude_states_growth.csv"
NAMES = {"AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California", "CO": "Colorado", "FL": "Florida",
         "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "MI": "Michigan",
         "MO": "Missouri", "MS": "Mississippi", "MT": "Montana", "ND": "North Dakota", "NE": "Nebraska", "NM": "New Mexico", "NV": "Nevada",
         "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "PA": "Pennsylvania", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
         "UT": "Utah", "VA": "Virginia", "WV": "West Virginia", "WY": "Wyoming"}


def compute(in_dir=None):
    d = read_table("eia_crude_production_state_monthly", in_dir, keep=lambda c: c["variable"] == "field_production_per_day")
    if d.empty:
        raise NoData("no crude production rows")
    d["month"] = d["ts_utc"].str[:7]
    names = {}
    for e in d["entity"].unique():
        m = STATE.match(e)
        if m:
            names[e] = NAMES.get(m.group(1), m.group(1))
    names[GULF], names[US] = "Federal offshore Gulf", "United States"
    d = d[d["entity"].isin(names)]
    held = {(r["entity"], r["month"]): (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    states = [e for e in names if e not in (GULF, US)]
    last = min(max(m for (e, m) in held if e == s) for s in states if any(k[0] == s for k in held))
    y, mo = int(last[:4]), last[5:7]
    first = f"{y - 1}-{mo}"
    rows = []
    for e, nm in sorted(names.items(), key=lambda x: x[1]):
        a, b = held.get((e, first)), held.get((e, last))
        rows.append({"area": nm, "kind": "us" if e == US else ("offshore" if e == GULF else "state"), "entity": e,
                     "month_before": first, "kbbl_d_before": None if a is None else a[0], "month_latest": last,
                     "kbbl_d_latest": None if b is None else b[0], "table": TABLES[0], "read": max(x[1] for x in (a, b) if x) if (a or b) else None})
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES]}


def numbers(rows):
    st = [r for r in rows if r["kind"] == "state" and r["kbbl_d_before"] is not None and r["kbbl_d_latest"] is not None]
    for r in st:
        r["change"] = round(r["kbbl_d_latest"] - r["kbbl_d_before"], 6)
    top = max(st, key=lambda r: r["change"])
    low = min(st, key=lambda r: r["change"])
    us = next(r for r in rows if r["kind"] == "us")
    out = {"month_before": top["month_before"], "month_latest": top["month_latest"], "top_state": top["area"],
           "top_change_kbbl_d": top["change"], "top_before_kbbl_d": top["kbbl_d_before"], "top_latest_kbbl_d": top["kbbl_d_latest"],
           "fall_state": low["area"], "fall_change_kbbl_d": low["change"], "states_ranked": len(st),
           "us_before_kbbl_d": us["kbbl_d_before"], "us_latest_kbbl_d": us["kbbl_d_latest"],
           "us_change_kbbl_d": round(us["kbbl_d_latest"] - us["kbbl_d_before"], 6) if us["kbbl_d_before"] is not None and us["kbbl_d_latest"] is not None else None}
    for r in rows:
        r.pop("change", None)
    return out


def card(rows, meta, n):
    sub = (f"Between {n['month_before']} and {n['month_latest']}, crude output grew most in {n['top_state']}: "
           f"{fmt(n['top_change_kbbl_d'], 0)} thousand barrels a day more, to {fmt(n['top_latest_kbbl_d'], 0)}")
    why = (f"EIA's field production by state, thousand barrels a day, {n['month_latest']} against {n['month_before']}, {n['states_ranked']} states ranked: "
           f"{n['top_state']} {fmt(n['top_before_kbbl_d'], 0)} to {fmt(n['top_latest_kbbl_d'], 0)} ({fmt(n['top_change_kbbl_d'], 0)}); the largest fall was "
           f"{n['fall_state']} ({fmt(n['fall_change_kbbl_d'], 0)}). The US as a whole: {fmt(n['us_before_kbbl_d'], 0)} to {fmt(n['us_latest_kbbl_d'], 0)} "
           f"({fmt(n['us_change_kbbl_d'], 0)}). The federal offshore Gulf is not a state and is not ranked. EIA revises recent months.")
    st = sorted([r for r in rows if r["kind"] == "state" and r["kbbl_d_before"] is not None and r["kbbl_d_latest"] is not None],
                key=lambda r: r["kbbl_d_latest"] - r["kbbl_d_before"], reverse=True)[:10]
    chart = {"kind": "bars_free", "x": [r["area"] for r in st], "x_label": "State (the ten largest changes)",
             "series": [{"name": f"Change, {n['month_before']} to {n['month_latest']}, thousand barrels a day", "type": "bar", "unit": "kbbl/d",
                         "values": [round(r["kbbl_d_latest"] - r["kbbl_d_before"], 1) for r in st]}],
             "y_left_label": "thousand barrels a day", "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{n['top_state']}, thousand barrels a day", n["month_before"], fmt(n["top_before_kbbl_d"], 0), n["month_latest"], fmt(n["top_latest_kbbl_d"], 0)),
                         callout("United States, thousand barrels a day", n["month_before"], fmt(n["us_before_kbbl_d"], 0), n["month_latest"], fmt(n["us_latest_kbbl_d"], 0))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, crude_states_growth). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, na_values=[""])
s = d[d["kind"] == "state"].dropna(subset=["kbbl_d_before", "kbbl_d_latest"]).copy()
s["change"] = s["kbbl_d_latest"] - s["kbbl_d_before"]
top = s.sort_values("change").iloc[-1]
low = s.sort_values("change").iloc[0]
us = d[d["kind"] == "us"].iloc[0]
print("top_state=%%s" %% top["area"])
print("top_change_kbbl_d=%%.3f" %% top["change"])
print("fall_state=%%s" %% low["area"])
print("fall_change_kbbl_d=%%.3f" %% low["change"])
print("states_ranked=%%d" %% len(s))
print("us_change_kbbl_d=%%.3f" %% (us["kbbl_d_latest"] - us["kbbl_d_before"]))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, crude_states_growth: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring kbbl_d_before kbbl_d_latest, replace force",
        "gen double change = kbbl_d_latest - kbbl_d_before",
        'list area change if kind == "us", noobs',
        'keep if kind == "state" & !missing(change)',
        'display "states_ranked=" _N',
        "gsort -change",
        'display "top_state=" area[1]',
        'display "top_change_kbbl_d=" %12.3f change[1]',
        'display "fall_state=" area[_N]',
        'display "fall_change_kbbl_d=" %12.3f change[_N]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW37 (6): where it fell is not where it grew
AVOID = tuple(globals().get("AVOID", ())) + (" fell", " fall", "declin", " drop", "shrank", "decreas", "least", "lowest")
