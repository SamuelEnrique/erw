"""Research answer: the generating capacity EIA's latest monthly inventory lists as planned to retire in a year, by state, for one technology or all.

Chain 910 (session 23171, the fifteenth thirty's qc01, an analyst's "How many MW of coal generating capacity does EIA's latest monthly
inventory list as planned to retire in 2026, and in which states?", taken by no answer: the capacity answers leave "planned" and "retire" to
none). EIA's Preliminary Monthly Electric Generator Inventory (Form EIA-860M), its operating generators as the warehouse holds them
(eia860m_operating_generators, one month, the file's own): the generators whose planned retirement date (planned_retirement_date, a month) is in
the year named, of the technology named (coal: EIA's technologies that name coal; natural gas, nuclear, petroleum, wind, solar, hydroelectric,
batteries the same; all technologies when none is named), their nameplate MW and net summer MW summed, ranked by state. A planned date is what
the operator reported to EIA, and can move; a generator that has retired is not in this table, and one whose planned month has passed while it
still operates is counted and said. One year is read; a year with none named is refused by name.
"""

import os
import re

import pandas as pd

from q_generation_mix import CODES, place_name
from research_common import NoData, callout, do_file, fmt, latest_month_check, month_taken_out, read_table, table_line

NAME = "planned_retirements"
TITLE = "GENERATING CAPACITY PLANNED TO RETIRE"
ASKS = ("How many MW of generating capacity (coal, natural gas, nuclear or another technology, or all) does EIA-860M's latest month list as "
        "planned to retire in a year, and in which states?")
EXAMPLE = "How many MW of coal generating capacity does EIA's latest monthly inventory list as planned to retire in 2026, and in which states?"
MATCH = [("retire", "retiring", "retirement", "shut down", "shutting down", "close", "closing", "closure"),
         ("planned", "plan to", "plans to", "planning to", "scheduled", "slated", "set to", "expected to", "due to", "announced", "will retire",
          "will close", "will shut", "to be retired", "to retire")]
AVOID = ("price", "cost", "earn", "revenue", "curtail", "queue", "forecast", "carbon", "co2", "emission", "nuclear outage", "refuel",
         "how many plants retired", "already retired", "retired in", "has retired", "have retired", "were retired", "was retired")
PLACES = set(CODES) | {"united states", "us", "u s"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True      # EIA-860M's own latest month, named, is read; any other month is refused (latest_month_check)
# a year to come is read: a planned retirement date is a figure EIA-860M published (engine: PUBLISHED_AHEAD), not a forecast of the ERW's.
# "Will", "going to" and "expected to" stay refused as forecasts by the engine, before this answer is asked
PUBLISHED_AHEAD = True
TABLES = ["eia860m_operating_generators"]
TECH = [("coal", ("coal",), "coal"), ("natural gas", ("natural gas",), "natural gas"), (" gas", ("natural gas",), "natural gas"),
        ("nuclear", ("nuclear",), "nuclear"), ("petroleum", ("petroleum",), "petroleum"), (" oil", ("petroleum",), "petroleum"),
        ("wind", ("wind",), "wind"), ("solar", ("solar",), "solar"), ("hydro", ("hydroelectric",), "hydroelectric"),
        ("batter", ("batteries",), "battery"), ("storage", ("batteries",), "battery")]
TOP = 10
CSV_NAME = "erw_2026_research_planned_retirements.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads the generators planned to retire in one")
    if not years:
        raise NoData("the question names no year; this answer reads the generators EIA-860M lists as planned to retire in one year named")
    techs = sorted({(label, words) for w, words, label in TECH if w in q})
    if len(techs) > 1:
        raise NoData(f"the question names more than one technology ({', '.join(t[0] for t in techs)}); this answer reads one, or all")
    states = sorted({c for s, c in CODES.items() if f" {s} " in q and c != "PR"})
    if len(states) > 1:
        raise NoData("the question names more than one state; this answer reads one state, or ranks them all")
    return years[0], (techs[0] if techs else None), (states[0] if states else None)


def compute(in_dir=None, question=None):
    question, month_named = month_taken_out(question)
    year, tech, state = read_question(question)
    d = read_table(TABLES[0], in_dir)
    # session 30072: EIA prints some planned closings as a year with no month; the row counts in its year and its month stays blank
    planned = d["planned_retirement_date"].fillna("").astype(str)
    in_year = planned.str[:4]
    if "planned_retirement_year" in d.columns:
        in_year = in_year.where(in_year.str.len() == 4, d["planned_retirement_year"].fillna("").astype(str).str[:4])
    d = d.assign(planned_retirement_date=planned)[d["technology"].notna() & in_year.eq(year)]
    if tech:
        d = d[d["technology"].astype(str).str.lower().apply(lambda t: any(w in t for w in tech[1]))]
    if state:
        d = d[d["state"] == state]
    vint = sorted({str(v) for v in d["vintage"].dropna()}) if not d.empty else sorted({str(v) for v in read_table(TABLES[0], in_dir)["vintage"].dropna()})
    if len(vint) != 1:
        raise NoData(f"the table holds more than one month ({', '.join(vint)})")
    latest_month_check(month_named, vint[0][:7])
    what = f"{tech[0]} " if tech else ""
    where = f" in {place_name(state)}" if state else ""
    if d.empty:
        raise NoData(f"EIA-860M for {pd.Period(vint[0][:7], 'M').strftime('%B %Y')} lists no operating {what}generator{where} with a planned retirement "
                     f"in {year}")
    rows = [{"entity": r["entity_id"], "plant": r["name"], "plant_id": r["plant_id"], "generator_id": r["generator_id"], "state": r["state"],
             "technology": r["technology"], "nameplate_mw": float(r["nameplate_mw"]),
             "net_summer_mw": float(r["net_summer_mw"]) if str(r["net_summer_mw"]).strip() not in ("", "nan") else None,
             "planned_retirement_month": str(r["planned_retirement_date"])[:7], "month": vint[0][:7], "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in d.iterrows()]
    label = pd.Period(vint[0][:7], "M").strftime("%B %Y")
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "year": year, "tech": tech[0] if tech else None, "state": state, "label": label,
                  "file_month": vint[0][:7],
                  "asks": f"How many MW of {what}generating capacity does EIA-860M for {label} list as planned to retire in {year}{where}, and in which "
                          "states?"}


def numbers(rows):
    by = {}
    for r in rows:
        u, mw = by.get(r["state"], (0, 0.0))
        by[r["state"]] = (u + 1, mw + r["nameplate_mw"])
    ranked = sorted(by.items(), key=lambda x: (-x[1][1], x[0]))
    out = {"units": len(rows), "plants": len({r["plant_id"] for r in rows}), "nameplate_mw": round(sum(r["nameplate_mw"] for r in rows), 6),
           "net_summer_mw": round(sum(r["net_summer_mw"] or 0 for r in rows), 6), "units_no_summer": sum(1 for r in rows if r["net_summer_mw"] is None),
           "states": len(by), "past_due": sum(1 for r in rows if r["planned_retirement_month"] and r["planned_retirement_month"] < r["month"])}
    for k, (s, (u, mw)) in enumerate(ranked[:TOP], 1):
        out[f"state{k}"], out[f"state{k}_mw"], out[f"state{k}_units"] = s, round(mw, 6), u
    return out


def card(rows, meta, n):
    what = f"{meta['tech']} " if meta["tech"] else ""
    unit = "generator" if n["units"] == 1 else "generators"
    lst = "; ".join(f"{place_name(n[f'state{k}'])} {fmt(n[f'state{k}_mw'], 1)} MW ({fmt(n[f'state{k}_units'], 0)} "
                    f"{'unit' if n[f'state{k}_units'] == 1 else 'units'})" for k in range(1, TOP + 1) if f"state{k}" in n)
    more = f", and {fmt(n['states'] - TOP, 0)} more" if n["states"] > TOP else ""
    sub = (f"EIA-860M for {meta['label']} lists {fmt(n['units'], 0)} operating {what}{unit} at {fmt(n['plants'], 0)} "
           f"{'plant' if n['plants'] == 1 else 'plants'}, {fmt(n['nameplate_mw'], 1)} MW of nameplate capacity ({fmt(n['net_summer_mw'], 1)} MW net summer), "
           f"with a planned retirement in {meta['year']}"
           + (f", in {place_name(meta['state'])}" if meta["state"] else f", in {fmt(n['states'], 0)} {'state' if n['states'] == 1 else 'states'}: {lst}{more}"))
    months = {}
    for r in rows:
        months[r["planned_retirement_month"]] = months.get(r["planned_retirement_month"], 0) + r["nameplate_mw"]
    when = ", ".join([f"{pd.Period(m, 'M').strftime('%B')} {fmt(v, 1)} MW" for m, v in sorted(months.items()) if m]
                     + ([f"no month given {fmt(months[''], 1)} MW"] if "" in months else []))
    why = (f"EIA's Preliminary Monthly Electric Generator Inventory (Form EIA-860M) for {meta['label']}, its operating generators "
           f"(eia860m_operating_generators): those whose planned retirement is in {meta['year']}"
           + (f" and whose technology names {meta['tech']}" if meta["tech"] else "") + f", by planned month: {when}. "
           "A planned date is what the operator reported to EIA and can move; a generator already retired is not in this table. "
           "Nameplate MW is the generator's rating as EIA lists it; net summer MW is what it can deliver at the summer peak."
           + (f" {fmt(n['past_due'], 0)} of them {'has' if n['past_due'] == 1 else 'have'} a planned month before {meta['label']} and still "
              f"{'operates' if n['past_due'] == 1 else 'operate'} in it." if n["past_due"] else "")
           + (f" {fmt(n['units_no_summer'], 0)} list no net summer MW, counted as none in that sum." if n["units_no_summer"] else ""))
    ks = [k for k in range(1, TOP + 1) if f"state{k}" in n]
    chart = {"kind": "bars_free", "x": [n[f"state{k}"] for k in ks], "x_label": f"State, {what}generators planned to retire in {meta['year']}",
             "series": [{"name": "Nameplate MW", "type": "bar", "unit": "MW", "values": [round(n[f"state{k}_mw"], 1) for k in ks]}],
             "y_left_label": "MW", "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Planned to retire in {meta['year']}", "generators", fmt(n["units"], 0), "nameplate MW", fmt(n["nameplate_mw"], 1))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, planned_retirements). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"plant_id": str})
print("units=%%d" %% len(d))
print("plants=%%d" %% d["plant_id"].nunique())
print("nameplate_mw=%%.3f" %% d["nameplate_mw"].sum())
print("net_summer_mw=%%.3f" %% d["net_summer_mw"].fillna(0).sum())
print("states=%%d" %% d["state"].nunique())
s = d.groupby("state")["nameplate_mw"].sum().sort_values(ascending=False)
print("state1_mw=%%.3f" %% s.iloc[0])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, planned_retirements: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring nameplate_mw, replace force",
        'display "units=" _N',
        "collapse (sum) nameplate_mw, by(state)",
        "gsort -nameplate_mw state",
        'display "state1_mw=" %12.3f nameplate_mw[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)
