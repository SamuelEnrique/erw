"""Research answer: which counties of a state hold the most battery storage operating, or how much operates in one county.

Chain 910 (session 23022; the second thirty's d08, "Which county in Texas has the most battery storage operating?", and
the fifth twenty's e20, a county named; both were given the state's total by the battery card until it stopped taking a
county, and then went to no answer). EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M) as the warehouse
holds it, its latest month: the operating generators whose technology is Batteries, each with the state and the county
EIA lists for its plant. One state is read; within it the counties are ranked by nameplate MW, or the one county named is
given with its place in that ranking and its share of the state's MW.

What it is not: a county's MW is where the plants stand, not where their power is used, which load zone or node they
settle at, or what was planned or is in a queue. Generators under 1 MW are not in EIA-860M. A generator whose county
EIA leaves blank is in the state's total and in no county; the card says how many.
"""

import os
import re

import pandas as pd

from engine_places import ALL_STATES
from q_generation_mix import CODES, place_name, states_in
from research_common import NoData, callout, do_file, fmt, latest_month_check, month_taken_out, read_table, table_line

NAME = "battery_counties"
TITLE = "BATTERY STORAGE OPERATING, BY COUNTY"
ASKS = ("Which counties of a state have the most battery storage operating in the latest month EIA-860M gives, or how many MW operate in one "
        "county named with its state?")
EXAMPLE = "Which county in Texas has the most battery storage operating?"
MATCH = [("batter", "battery storage", "energy storage"), (" county", " counties")]
AVOID = ("earn", "revenue", "premium", "spread", "price", "charge", "carbon", "co2", "hour", "planned", "retire", "queue", " gas", "forecast",
         "how many counties", "number of counties", "least", "fewest", "smallest", "lowest")
# chain 910 (session 23072, the eighth thirty's ja05, "Which Texas counties added the most battery MW in 2025?", picked by no answer: "added",
# "began operating", "came online" and "new" were in AVOID). They are read now: with one year, the generators of EIA-860M's latest month
# whose operating year is that year; without a year, refused by name
ADDED = re.compile(r"\b(added|adding|adds|add|began operating|begun operating|started operating|came online|came on line|come online|"
                   r"entered service|went into service|placed in service|installed|newly built|built|new)\b")
SPAN_WORDS = re.compile(r"\b(since|between|from (?:19|20)\d\d|through|last (?:\w+ )?years?|past (?:\w+ )?years?|each year|per year|by year|a year)\b")
PLACES = set(ALL_STATES)
COVERS = {"capacity"}
TAKES_QUESTION = True
ANY_MONTH = True      # EIA-860M's own latest month, named, is read; any other month is refused (latest_month_check)
ANY_YEAR = True      # session 23072: a year is read only as the year batteries were added; any other year is refused in compute, by name
TABLES = ["eia860m_operating_generators"]
CSV_NAME = "erw_2026_research_battery_counties.csv"
TOP = 5
NOT_A_NAME = {"which", "what", "each", "every", "a", "the", "one", "any", "by", "per", "that", "this", "its", "their", "same", "single", "other", "another"}


def read_state(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    states = states_in(q)
    if "west virginia" in states and "virginia" in states and q.count(" virginia ") == q.count(" west virginia "):
        states.remove("virginia")
    if len(states) != 1:
        raise NoData("the question names no state, or more than one; this answer reads the counties of one state")
    return CODES[states[0]], q


def county_asked(q, known):
    """The county the question names, as the table writes it, or None when it asks which county; a name the state's rows do not hold is NoData."""
    for name in sorted(known, key=len, reverse=True):
        low = " " + re.sub(r"[^a-z0-9 ]+", " ", name.lower()).strip() + " "
        if f"{low}county " in q or f" county of{low}" in q:
            return name
    m = re.search(r" ((?:[a-z]+ ){1,3})county ", q)
    if m:
        words = [w for w in m.group(1).split() if w not in NOT_A_NAME and w not in ("in", "of", "does", "do", "is", "are", "has", "have", "with")]
        if words and not re.search(r" (which|what|each|every) (?:[a-z]+ )?count(?:y|ies) ", q):
            raise NoData(f"EIA-860M lists no operating battery in a county the question's words name ({' '.join(words).title()} County) in the state named")
    return None


def compute(in_dir=None, question=None):
    question, month_named = month_taken_out(question)
    place, q = read_state(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    added = ADDED.search(q)
    if years and not added:
        raise NoData("EIA-860M is held for its latest month only; this answer does not read the counties as of a year named (asked what was "
                     "added in a year, it gives the batteries of the latest month that began operating in that year)")
    if added and not years:
        raise NoData(f"the question asks what was {added.group(1)} and names no year; this answer gives the batteries of EIA-860M's latest month "
                     "that began operating in one year named, or all the batteries operating")
    if len(years) > 1 or (added and SPAN_WORDS.search(q)):
        raise NoData("the question names more than one year, or a span of years; this answer gives the batteries that began operating in one year")
    year = int(years[0]) if years else None
    d = read_table("eia860m_operating_generators", in_dir, keep=lambda c: (c["technology"] == "Batteries") & (c["state"] == place))
    where = place_name(place)
    if d.empty:
        raise NoData(f"no operating batteries are listed for {where}")
    vint = sorted(d["vintage"].unique())
    if len(vint) != 1:
        raise NoData(f"the table holds more than one month ({', '.join(vint)})")
    latest_month_check(month_named, str(vint[0])[:7])
    held_year = int(str(vint[0])[:4])
    if year is not None:      # session 23072: the batteries of the latest month that began operating in the year named
        if year > held_year:
            raise NoData(f"EIA-860M's latest month held is {pd.Period(vint[0], 'M').strftime('%B %Y')}; {year} is after it")
        d = d[pd.to_numeric(d["operating_year"], errors="coerce") == year]
        if d.empty:
            raise NoData(f"no battery operating in {where} in {pd.Period(vint[0], 'M').strftime('%B %Y')} began operating in {year}, as EIA-860M lists them")
    d = d.assign(county=d["county"].fillna("").astype(str).str.strip())
    asked = county_asked(q, {c for c in d["county"].unique() if c})
    rows = [{"entity": r["entity_id"], "name": r["name"], "state": r["state"], "county": r["county"], "nameplate_mw": float(r["nameplate_mw"]),
             "operating_year": r["operating_year"], "asked_county": asked or "", "month": vint[0], "added_year": year or "", "table": TABLES[0],
             "read": r["retrieved_at"]}
            for _, r in d.sort_values(["county", "entity_id"]).iterrows()]
    label = pd.Period(vint[0], "M").strftime("%B %Y")
    began = ""
    if year is not None:
        began = f" that began operating in {year}" + (f" (to {label}, the latest month held)" if year == held_year else "")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "where": where, "label": label, "asked": asked, "year": year, "began": began,
                  "asks": (f"How many MW of battery storage{began} were operating in {asked} County, {where}, in {label} (EIA-860M's latest month held), "
                           "and where does it stand among the state's counties?" if asked else
                           f"Which counties of {where} had the most battery storage{began} operating in {label} (EIA-860M's latest month held)?")}


def ranking(rows):
    """[(county, MW, generators)] largest first, a tie by the county's name; the generators with no county are left out."""
    by = {}
    for r in rows:
        if r["county"]:
            mw, k = by.get(r["county"], (0.0, 0))
            by[r["county"]] = (mw + float(r["nameplate_mw"]), k + 1)
    return sorted(((c, round(mw, 6), k) for c, (mw, k) in by.items()), key=lambda x: (-x[1], x[0]))


def numbers(rows):
    rank = ranking(rows)
    state_mw = round(sum(float(r["nameplate_mw"]) for r in rows), 6)
    n = {"month": rows[0]["month"], "state_mw": state_mw, "state_generators": len(rows), "counties": len(rank),
         "no_county_generators": sum(1 for r in rows if not r["county"])}
    for i, (c, mw, k) in enumerate(rank[:TOP], 1):
        n[f"top_{i}_county"], n[f"top_{i}_mw"], n[f"top_{i}_generators"] = c, mw, k
    asked = rows[0].get("asked_county") or ""
    if asked:
        at = next(i for i, x in enumerate(rank, 1) if x[0] == asked)
        _, mw, k = rank[at - 1]
        n.update({"county_mw": mw, "county_generators": k, "county_rank": at, "county_share_pct": round(mw / state_mw * 100, 6) if state_mw > 0 else None})
    return n


def ordinal(k):
    return f"{k}{'th' if 10 <= k % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"


def card(rows, meta, n):
    where, label = meta["where"], meta["label"]
    tops = [(n[f"top_{i}_county"], n[f"top_{i}_mw"], n[f"top_{i}_generators"]) for i in range(1, TOP + 1) if f"top_{i}_county" in n]
    if not tops:
        raise NoData(f"EIA-860M gives no county for the batteries operating in {where}")
    gens = lambda k: f"{fmt(k, 0)} battery generator{'s' if k != 1 else ''}"      # noqa: E731
    if meta.get("asked"):
        share = f", {fmt(n['county_share_pct'], 1)}% of the state's {fmt(n['state_mw'], 0)} MW" if n["county_share_pct"] is not None else ""
        sub = (f"In {label}, {fmt(n['county_mw'], 0)} MW of battery storage was operating in {meta['asked']} County, {where} "
               f"({gens(n['county_generators'])} EIA-860M lists){share}; it is {ordinal(n['county_rank'])} of the state's {fmt(n['counties'], 0)} counties "
               "with a battery")
    else:
        c, mw, k = tops[0]
        rest = "; then " + ", ".join(f"{c2} ({fmt(mw2, 0)} MW)" for c2, mw2, _ in tops[1:]) if len(tops) > 1 else ""
        sub = (f"In {label}, the most battery storage operating in {where} was in {c} County, {fmt(mw, 0)} MW in {gens(k)} EIA-860M lists{rest}; the "
               f"state's {fmt(n['state_mw'], 0)} MW stand in {fmt(n['counties'], 0)} counties")
    if meta.get("year") is not None:      # session 23072: the batteries that began operating in the year named
        began = meta["began"]
        if meta.get("asked"):
            sub = (f"Of the battery storage operating in {where} in {label}, {fmt(n['county_mw'], 0)} MW{began} stands in {meta['asked']} County "
                   f"({gens(n['county_generators'])} EIA-860M lists), {fmt(n['county_share_pct'], 1)}% of the state's {fmt(n['state_mw'], 0)} MW{began}; "
                   f"it is {ordinal(n['county_rank'])} of the {fmt(n['counties'], 0)} counties with such a battery")
        else:
            sub = (f"Of the battery storage operating in {where} in {label}, the most{began} stands in {c} County, {fmt(mw, 0)} MW in {gens(k)} "
                   f"EIA-860M lists{rest}; the state's {fmt(n['state_mw'], 0)} MW{began} stand in {fmt(n['counties'], 0)} counties")
    why = (f"EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M), the operating generators of its latest month held whose technology is "
           f"Batteries, in {where}: nameplate MW summed by the county EIA lists for each generator's plant ({fmt(n['state_generators'], 0)} generators, "
           f"{fmt(n['state_mw'], 0)} MW in the state). "
           + (f"{fmt(n['no_county_generators'], 0)} of them carry no county and are in the state's total and in no county. " if n["no_county_generators"] else "")
           + "The five largest: " + "; ".join(f"{c} {fmt(mw, 0)} MW ({k})" for c, mw, k in tops)
           + ". A county's MW is where the plants stand: not where their power is used, the load zone or node they settle at, or what is planned. "
           "Generators under 1 MW are not in EIA-860M."
           + (f" Added in {meta['year']} is read as EIA-860M's operating year: the generators operating in {label} whose operating year is "
              f"{meta['year']}. A battery that began operating in {meta['year']} and has retired since is not in the latest month's operating list "
              "and is not counted; a battery's MW is its present nameplate, not what it had when it began."
              if meta.get("year") is not None else ""))
    chart = {"kind": "bars_free", "x": [c for c, _, _ in tops], "x_label": f"County, {where}, {label}",
             "series": [{"name": "Battery storage operating" + (meta.get("began") or "") + ", nameplate MW", "type": "bar", "unit": "MW",
                         "values": [round(mw, 1) for _, mw, _ in tops]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Battery storage operating, {where}" + (f", began operating in {meta['year']}" if meta.get("year") is not None else ""),
                                 "largest county", f"{tops[0][0]}: {fmt(tops[0][1], 0)} MW",
                                 "the state", f"{fmt(n['state_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_counties). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype={"county": str, "asked_county": str})
d["nameplate_mw"] = d["nameplate_mw"].astype(float)
print("state_mw=%%.3f" %% d["nameplate_mw"].sum())
print("state_generators=%%d" %% len(d))
print("no_county_generators=%%d" %% (d["county"] == "").sum())
g = d[d["county"] != ""].groupby("county")["nameplate_mw"].agg(["sum", "count"]).reset_index()
g["neg"] = -g["sum"]
g = g.sort_values(["neg", "county"]).reset_index(drop=True)      # largest first, a tie by the county's name
print("counties=%%d" %% len(g))
for i in range(min(5, len(g))):
    print("top_%%d_county=%%s" %% (i + 1, g["county"][i]))
    print("top_%%d_mw=%%.3f" %% (i + 1, g["sum"][i]))
    print("top_%%d_generators=%%d" %% (i + 1, g["count"][i]))
asked = d["asked_county"].iloc[0]
if asked:
    at = int(g.index[g["county"] == asked][0])
    print("county_mw=%%.3f" %% g["sum"][at])
    print("county_generators=%%d" %% g["count"][at])
    print("county_rank=%%d" %% (at + 1))
    print("county_share_pct=%%.6f" %% (g["sum"][at] / d["nameplate_mw"].sum() * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_counties: reproduces the card's ranking of counties from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring nameplate_mw, replace force",
        "egen state_mw = total(nameplate_mw)",
        'display "state_mw=" %14.3f state_mw[1]',
        'display "state_generators=" _N',
        'drop if county == ""',
        "gen generators = 1",
        "collapse (sum) nameplate_mw generators (first) state_mw, by(county)",
        "gen share_pct = nameplate_mw / state_mw * 100",
        "gsort -nameplate_mw county",
        "gen rank = _n",
        'display "counties=" _N',
        "format nameplate_mw %14.3f",
        "list rank county nameplate_mw generators share_pct if rank <= 5, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
