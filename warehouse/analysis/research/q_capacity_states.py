"""Research answer: which states have the most generating capacity of one technology operating.

Chain 910 (session 23025; the third thirty's x07, "Which three states have the most solar generating capacity
operating?", which the generator card gave the country's total until it stopped taking a ranking, and which then went
to no answer). EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M) as the warehouse holds it, its latest
month: the operating generators of one technology as the generator card reads it (q_capacity_by_technology.TECH: EIA's
own technology names for solar, wind, nuclear, coal, natural gas, hydro and geothermal), nameplate MW summed by state and
ranked, the largest first, a tie by the state's code. The number of states asked for is read (two to ten; five when none
is named).

What it is not: nameplate MW of generators of 1 MW or more, so rooftop solar is not in it; where the plants stand, not
where the power is used; what operates in the table's month, not what was added, is planned or stands in a queue.
Battery storage has its own answer (q_battery_states).
"""

import os
import re

import pandas as pd

from q_capacity_by_technology import TECH, WORDS
from q_generation_mix import CODES, place_name
from research_common import NoData, callout, do_file, fmt, latest_month_check, month_taken_out, read_table, table_line

NAME = "capacity_states"
TITLE = "GENERATING CAPACITY OPERATING, BY STATE"
ASKS = ("Which states have the most solar, wind, nuclear, coal, natural gas, hydro or geothermal generating capacity operating in the latest month "
        "EIA-860M gives?")
EXAMPLE = "Which states have the most solar generating capacity operating?"
MATCH = [tuple(WORDS),
         ("which state", "what state", "which states", "what states", "states have", "state has the most", "top state", "leading state", "rank the states",
          "states ranked", "by state", "three states", "five states", "ten states", "which three", "which five", "which ten"),
         ("mw", "megawatt", "gigawatt", "capacity", "installed", "generators")]
AVOID = ("generation", "generated", "twh", "gwh", "mwh", "share", "batter", "storage", "price", "cost", "earn", "revenue", "curtail", "planned", "retire",
         "queue", "proposed", "under construction", "forecast", "spot", "lng", "pipeline", "carbon", "co2", "emission", "factor", "added", "began operating",
         "came online", " new ", "least", "fewest", "smallest", "lowest", "how many states", "number of states", " county", " counties")
PLACES = set()
COVERS = {"capacity"}
TAKES_QUESTION = True
ANY_MONTH = True      # EIA-860M's own latest month, named, is read; any other month is refused (latest_month_check)
TABLES = ["eia860m_operating_generators"]
CSV_NAME = "erw_2026_research_capacity_states.csv"
COUNT = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
NAMES = {c: place_name(c) for c in set(CODES.values())}


def read_question(question):
    """(the technology, how many states)."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    techs = sorted({key for w, key in WORDS.items() if f" {w.replace('-', ' ')} " in q})
    if len(techs) != 1:
        raise NoData("the question names no technology this answer reads (solar, wind, nuclear, coal, natural gas, hydro, geothermal), or more than one")
    tech = techs[0]
    if tech == "wind" and (" offshore " in q) != (" onshore " in q):
        tech = "offshore wind" if " offshore " in q else "onshore wind"
    if re.search(r"\b(19|20)\d\d\b", q):
        raise NoData("EIA-860M is held for its latest month only; this answer does not rank the states as of a year named")
    m = re.search(r" (?:top |which |what |the )?(\d+|" + "|".join(COUNT) + r") (?:leading |largest |biggest |top )?states ", q)
    k = (int(m.group(1)) if m.group(1).isdigit() else COUNT[m.group(1)]) if m else 5
    more = re.search(r" (eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|dozen|all|every) "
                     r"(?:the |of the |fifty )?states ", q)
    if more:      # a count this answer cannot read is not taken as none named ("which twenty states" was given five)
        raise NoData(f"the question asks for {more.group(1)} states; this answer ranks two to ten")
    if not 2 <= k <= 10:
        raise NoData(f"the question asks for {k} states; this answer ranks two to ten")
    return tech, k


def compute(in_dir=None, question=None):
    question, month_named = month_taken_out(question)
    tech, k = read_question(question)
    word, eia = TECH[tech]
    d = read_table("eia860m_operating_generators", in_dir, keep=lambda c: c["technology"].isin(eia))
    if d.empty:
        raise NoData(f"no operating {word} generators are listed")
    vint = sorted(d["vintage"].unique())
    if len(vint) != 1:
        raise NoData(f"the table holds more than one month ({', '.join(vint)})")
    latest_month_check(month_named, str(vint[0])[:7])
    rows = [{"entity": r["entity_id"], "name": r["name"], "state": str(r["state"] or "").strip(), "technology": r["technology"],
             "nameplate_mw": float(r["nameplate_mw"]), "top_n": k, "month": vint[0], "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in d.sort_values(["state", "entity_id"]).iterrows()]
    label = pd.Period(vint[0], "M").strftime("%B %Y")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "label": label, "word": word, "eia": eia, "k": k,
                  "asks": f"Which {k} states had the most {word} generating capacity operating in {label} (EIA-860M's latest month held)?"}


def ranking(rows):
    """[(state code, MW, generators)] largest first, a tie by the state's code; a generator with no state is left out."""
    by = {}
    for r in rows:
        if r["state"]:
            mw, n = by.get(r["state"], (0.0, 0))
            by[r["state"]] = (mw + float(r["nameplate_mw"]), n + 1)
    return sorted(((s, round(mw, 6), n) for s, (mw, n) in by.items()), key=lambda x: (-x[1], x[0]))


def numbers(rows):
    rank = ranking(rows)
    k = int(rows[0]["top_n"])
    us = round(sum(float(r["nameplate_mw"]) for r in rows), 6)
    n = {"month": rows[0]["month"], "us_mw": us, "us_generators": len(rows), "states": len(rank), "top_n": k}
    top = 0.0
    for i, (s, mw, g) in enumerate(rank[:k], 1):
        n[f"top_{i}_state"], n[f"top_{i}_mw"], n[f"top_{i}_generators"] = s, mw, g
        top += mw
    n["top_share_pct"] = round(top / us * 100, 6) if us > 0 else None
    return n


def card(rows, meta, n):
    word, label = meta["word"], meta["label"]
    tops = [(n[f"top_{i}_state"], n[f"top_{i}_mw"], n[f"top_{i}_generators"]) for i in range(1, n["top_n"] + 1) if f"top_{i}_state" in n]
    if not tops:
        raise NoData(f"EIA-860M gives no state for the {word} generators operating")
    name = lambda code: NAMES.get(code, code)      # noqa: E731
    first = tops[0]
    rest = "; then " + ", ".join(f"{name(s)} ({fmt(mw, 0)} MW)" for s, mw, _ in tops[1:]) if len(tops) > 1 else ""
    share = f", {fmt(n['top_share_pct'], 0)}% of it in these {len(tops)}" if n["top_share_pct"] is not None and len(tops) > 1 else ""
    sub = (f"In {label}, the most {word} generating capacity (nameplate) operating was in {name(first[0])}, {fmt(first[1], 0)} MW in "
           f"{fmt(first[2], 0)} generator{'s' if first[2] != 1 else ''} EIA-860M lists{rest}; the country's {fmt(n['us_mw'], 0)} MW stand in {fmt(n['states'], 0)} state{'s' if n['states'] != 1 else ''} and "
           f"territories{share}")
    why = (f"EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M), the operating generators of its latest month held, EIA's technologies "
           f"{', '.join(meta['eia'])}: nameplate MW summed by the state EIA lists for each ({fmt(n['us_generators'], 0)} generators in all). The "
           # chain 910 (session 23176): one state alone (a gas kind added in a year can be) is said as the only one, not a KeyError
           + ({1: "only state", 2: "two largest", 3: "three largest", 4: "four largest", 5: "five largest", 6: "six largest", 7: "seven largest",
               8: "eight largest", 9: "nine largest", 10: "ten largest"}[len(tops)]) + ": "
           + "; ".join(f"{name(s)} {fmt(mw, 0)} MW ({fmt(g, 0)})" for s, mw, g in tops)
           + ". Generators under 1 MW (most rooftop solar among them) are not in EIA-860M. A state's MW is where the plants stand, in the table's "
           "month: not what was added, is planned or stands in a queue, and not where the power is used.")
    chart = {"kind": "bars_free", "x": [name(s) for s, _, _ in tops], "x_label": f"State, {word} capacity operating, {label}",
             "series": [{"name": "Nameplate MW operating", "type": "bar", "unit": "MW", "values": [round(mw, 1) for _, mw, _ in tops]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{word.capitalize()} capacity operating", "largest state", f"{name(first[0])}: {fmt(first[1], 0)} MW",
                                 "the country", f"{fmt(n['us_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, capacity_states). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype={"state": str})
d["nameplate_mw"] = d["nameplate_mw"].astype(float)
k = int(d["top_n"].iloc[0])
print("us_mw=%%.3f" %% d["nameplate_mw"].sum())
print("us_generators=%%d" %% len(d))
print("top_n=%%d" %% k)
g = d[d["state"] != ""].groupby("state")["nameplate_mw"].agg(["sum", "count"]).reset_index()
g["neg"] = -g["sum"]
g = g.sort_values(["neg", "state"]).reset_index(drop=True)      # largest first, a tie by the state's code
print("states=%%d" %% len(g))
top = 0.0
for i in range(min(k, len(g))):
    print("top_%%d_state=%%s" %% (i + 1, g["state"][i]))
    print("top_%%d_mw=%%.3f" %% (i + 1, g["sum"][i]))
    print("top_%%d_generators=%%d" %% (i + 1, g["count"][i]))
    top += g["sum"][i]
print("top_share_pct=%%.6f" %% (top / d["nameplate_mw"].sum() * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, capacity_states: reproduces the card's ranking of states from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring nameplate_mw top_n, replace force",
        "egen us_mw = total(nameplate_mw)",
        'display "us_mw=" %14.3f us_mw[1]',
        'display "us_generators=" _N',
        'drop if state == ""',
        "gen generators = 1",
        "collapse (sum) nameplate_mw generators (first) us_mw top_n, by(state)",
        "gen share_pct = nameplate_mw / us_mw * 100",
        "gsort -nameplate_mw state",
        "gen rank = _n",
        'display "states=" _N',
        "format nameplate_mw %14.3f",
        "list rank state nameplate_mw generators share_pct if rank <= top_n, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23155, the fourteenth thirty's pc03, a developer's "Which three states added the most wind capacity in 2025, and how many
# MW each?", given no answer: "added" was this answer's AVOID). EIA-860M lists each operating generator's operating year: the capacity a
# state added in a year is the nameplate MW of the generators of that technology whose operating year it is, among those operating in the
# table's month, ranked as before. So a generator that began in the year and retired before the table's month is not in it, and a
# generator's MW is as EIA lists it now; the card says so. A year not over in the table's month is refused, and so is "added" with no year
AVOID = tuple(a for a in AVOID if a not in ("added", "began operating", "came online", " new "))
ANY_YEAR = True
ADDED = re.compile(r"\b(?:add|adds|added|adding|built|build|brought (?:online|on line)|came (?:online|on line)|began operating|went into service|"
                   r"entered service|installed in|new)\b", re.IGNORECASE)
_compute_155 = compute
_card_155 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    added = ADDED.search(q) is not None
    if not added:
        return _compute_155(in_dir, question)
    if len(years) != 1:
        raise NoData("the question asks what was added and names " + ("no year" if not years else "more than one year")
                     + "; this answer ranks the states by the capacity that began operating in one year named")
    year = years[0]
    rows, meta = _compute_155(in_dir, re.sub(rf"\b{year}\b", " ", q))
    month = str(rows[0]["month"])[:7] if rows else ""
    if month and int(year) >= int(month[:4]):
        raise NoData(f"{year} is not over in EIA-860M's latest month held ({pd.Period(month, 'M').strftime('%B %Y')}); this answer ranks a whole year's "
                     "additions")
    d = read_table("eia860m_operating_generators", in_dir, usecols=["entity_id", "technology", "operating_year"],
                   keep=lambda c: c["technology"].isin(meta["eia"]))
    oy = {e: str(y).split(".")[0] for e, y in zip(d["entity_id"], d["operating_year"])}
    rows = [dict(r, operating_year=oy.get(r["entity"], "")) for r in rows if oy.get(r["entity"], "") == year]
    if not rows:
        raise NoData(f"no {meta['word']} generator operating in {meta['label']} lists {year} as its operating year")
    meta.update({"added_year": year, "asks": f"Which {meta['k']} states added the most {meta['word']} generating capacity in {year} (the generators "
                                             f"EIA-860M lists as operating in {meta['label']} whose operating year is {year})?"})
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_155(rows, meta, n)
    y = meta.get("added_year")
    if not y:
        return out
    word, label = meta["word"], meta["label"]
    tops = [(n[f"top_{i}_state"], n[f"top_{i}_mw"], n[f"top_{i}_generators"]) for i in range(1, n["top_n"] + 1) if f"top_{i}_state" in n]
    name = lambda code: NAMES.get(code, code)      # noqa: E731
    first = tops[0]
    rest = "; then " + ", ".join(f"{name(s)} ({fmt(mw, 0)} MW)" for s, mw, _ in tops[1:]) if len(tops) > 1 else ""
    share = f", {fmt(n['top_share_pct'], 0)}% of it in these {len(tops)}" if n["top_share_pct"] is not None and len(tops) > 1 else ""
    out["subtitle"] = (f"Of the {word} generating capacity that began operating in {y}, the most was added in {name(first[0])}, {fmt(first[1], 0)} MW "
                       f"in {fmt(first[2], 0)} generator{'s' if first[2] != 1 else ''}{rest}; the country added {fmt(n['us_mw'], 0)} MW in "
                       f"{fmt(n['states'], 0)} state{'s' if n['states'] != 1 else ''}{share} (EIA-860M, {label})")
    out["why"] = (f"EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M) of {label}, its operating generators of EIA's technologies "
                  f"{', '.join(meta['eia'])} whose operating year is {y} ({fmt(n['us_generators'], 0)} generators): nameplate MW summed by the state "
                  "EIA lists for each, the largest first. It is read from the latest inventory, so a generator that began operating in the year and "
                  "retired before it is not counted, and each generator's MW is as EIA lists it now. Generators under 1 MW are not in EIA-860M.")
    out["chart"]["x_label"] = f"State, {word} capacity that began operating in {y}"
    out["chart"]["series"][0]["name"] = f"Nameplate MW, operating year {y}"
    out["callouts"] = [callout(f"{word.capitalize()} capacity added in {y}", "largest state", f"{name(first[0])}: {fmt(first[1], 0)} MW",
                               "the country", f"{fmt(n['us_mw'], 0)} MW")]
    return out


# chain 910 (session 23176, the sixteenth thirty's rc01, a growth investor's "How many MW of natural gas combined-cycle capacity began operating
# in the US in 2025, and in which states?", given all natural gas). EIA lists gas generators by kind: combined cycle, combustion turbine,
# internal combustion engine, steam turbine. A kind named is read as EIA's one technology name for it (a "peaker" or "simple cycle" is a
# combustion turbine); with no word of gas beside it, a kind is read as gas's, and beside coal it is left to coal's reading (EIA's coal
# gasification combined cycle is coal's). Two kinds named are refused by name
from q_capacity_by_technology import GAS_WORD_176, KIND_WORDS_176, kind_176      # noqa: E402 (defined there, read by both)
MATCH = [tuple(MATCH[0]) + KIND_WORDS_176] + list(MATCH[1:])
_compute_176 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    global TECH
    q = (question or "").lower()
    kind = kind_176(question)
    if kind is None:
        return _compute_176(in_dir, question)
    keep = TECH
    TECH = dict(keep)
    TECH["gas"] = kind
    try:
        return _compute_176(in_dir, question if GAS_WORD_176.search(q) else f"{question} (natural gas)")
    finally:
        TECH = keep
# session 23176: the counts of states this answer ranks (two to ten) as the question says them; three, five and ten were the only ones
COUNTS_176 = tuple(f"{w} states" for w in ("two", "four", "six", "seven", "eight", "nine", "2", "3", "4", "5", "6", "7", "8", "9", "10")) + \
    tuple(f"which {w}" for w in ("two", "four", "six", "seven", "eight", "nine"))
MATCH = [MATCH[0], tuple(MATCH[1]) + COUNTS_176] + list(MATCH[2:])
