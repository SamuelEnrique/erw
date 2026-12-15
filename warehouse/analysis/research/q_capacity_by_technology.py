"""Research answer: how many MW of a technology (solar, wind, nuclear, coal, gas, hydro, geothermal) were operating in a
state or the US, in the latest month EIA-860M gives.

Chain 840 (part D2, the sixty's d01 and d08, refused until now). EIA's Preliminary Monthly Electric Generator Inventory (Form
EIA-860M), as the warehouse holds it (eia860m_operating_generators): one row per operating generator EIA-860M lists (meant
for 1 MW or more, though 3,817 of the October 2026 file's rows are smaller: chain 840, the fifth twenty's e01), with
its state, EIA's technology, nameplate capacity and net summer capacity (MW), as of the month of the file (the rows'
vintage). The question names the technology and the state (the US when it names none). Each word stands for EIA's own
technologies, listed in TECH and named on the card; batteries have their own answer (q_battery_capacity). Generators under
1 MW are not in EIA-860M (rooftop solar is not). The month is the file's own; an earlier month is not held in this table.
"""

import os
import re

import pandas as pd

from engine_places import ALL_STATES
from q_generation_mix import CODES, place_name, states_in
from research_common import NoData, callout, do_file, fmt, latest_month_check, month_taken_out, read_table, table_line

NAME = "capacity_by_technology"
TITLE = "GENERATING CAPACITY OPERATING"
ASKS = ("How many MW of solar, wind, nuclear, coal, natural gas, hydro or geothermal generators were operating in a state or the US "
        "in the latest month EIA-860M gives?")
TECH = {
    "solar": ("solar", ["Solar Photovoltaic", "Solar Thermal without Energy Storage", "Solar Thermal with Energy Storage"]),
    "wind": ("wind", ["Onshore Wind Turbine", "Offshore Wind Turbine"]),
    "offshore wind": ("offshore wind", ["Offshore Wind Turbine"]),      # chain 840 (window 2's row BW50): EIA lists offshore apart
    "onshore wind": ("onshore wind", ["Onshore Wind Turbine"]),
    "nuclear": ("nuclear", ["Nuclear"]),
    "coal": ("coal", ["Conventional Steam Coal", "Coal Integrated Gasification Combined Cycle"]),
    "gas": ("natural gas", ["Natural Gas Fired Combined Cycle", "Natural Gas Fired Combustion Turbine", "Natural Gas Steam Turbine",
                            "Natural Gas Internal Combustion Engine", "Other Natural Gas"]),
    "hydro": ("hydroelectric", ["Conventional Hydroelectric"]),
    "geothermal": ("geothermal", ["Geothermal"]),
}
WORDS = {"solar": "solar", "wind": "wind", "nuclear": "nuclear", "coal": "coal", "natural gas": "gas", "gas fired": "gas", "gas-fired": "gas",
         "hydro": "hydro", "hydroelectric": "hydro", "geothermal": "geothermal"}
MATCH = [tuple(WORDS), ("mw", "megawatt", "gigawatt", "capacity", "installed")]
AVOID = ("generation", "generated", "twh", "gwh", "mwh", "share", "batter", "storage", "price", "cost", "earn", "revenue", "curtail", "planned",
         "retire", "queue", "proposed", "under construction", "forecast", "spot", "lng", "pipeline", "carbon", "co2", "emission", "factor")
PLACES = set(ALL_STATES) | {"district of columbia", "washington dc", "washington d c", "puerto rico"}      # chain 840 (BW62)
COVERS = {"capacity"}
TAKES_QUESTION = True
ANY_MONTH = True      # chain 840 (BW71): EIA-860M's own latest month, named, is read; any other month is refused
# chain 910 (session 23020, the second thirty's d02): a year in which generators began operating is read, as the battery card reads it;
# a year named any other way is refused by name (EIA-860M is held for its latest month only)
ANY_YEAR = True
ADDED = (" added", " new ", " came online", " come online", " began operating", " begun operating", " commissioned", " brought online", " built",
         " entered service", " started operating")
TABLES = ["eia860m_operating_generators"]
CSV_NAME = "erw_2026_research_capacity_by_technology.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    techs = sorted({key for w, key in WORDS.items() if f" {w.replace('-', ' ')} " in q})
    if len(techs) != 1:
        raise NoData("the question names no technology this answer reads (solar, wind, nuclear, coal, natural gas, hydro, geothermal), or more than one")
    states = states_in(q)      # chain 840 (BW62)
    if "west virginia" in states and "virginia" in states and q.count(" virginia ") == q.count(" west virginia "):
        states.remove("virginia")
    if len(states) > 1:
        raise NoData("the question names more than one state; this answer reads one")
    tech = techs[0]
    if tech == "wind" and (" offshore " in q) != (" onshore " in q):
        tech = "offshore wind" if " offshore " in q else "onshore wind"
    return tech, (CODES[states[0]] if states else "US")


def compute(in_dir=None, question=None):
    question, month_named = month_taken_out(question)      # chain 840 (BW71)
    tech, place = read_question(question)
    ql = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", ql)))      # the latest month, if named, is already taken out
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads the generators that began operating in one")
    if years and not any(w in ql for w in ADDED):
        raise NoData(f"the question names {years[0]}; EIA-860M is held for its latest month only, so what was operating in a past year is not held; "
                     "the generators that began operating in a year and still operate are")
    word, eia = TECH[tech]
    d = read_table("eia860m_operating_generators", in_dir, keep=lambda c: c["technology"].isin(eia) & ((c["state"] == place) | (place == "US")))
    where = place_name(place)
    if d.empty:
        raise NoData(f"no operating {word} generators are listed for {where}")
    if years:
        d = d[d["operating_year"].astype(str).str[:4] == years[0]]
        if d.empty:
            raise NoData(f"no operating {word} generator that began operating in {years[0]} is listed for {where}")
    vint = sorted(d["vintage"].unique())
    if len(vint) != 1:
        raise NoData(f"the table holds more than one month ({', '.join(vint)})")
    latest_month_check(month_named, str(vint[0])[:7])
    num = lambda v: float(v) if str(v).strip() not in ("", "nan") else None      # noqa: E731
    rows = [{"entity": r["entity_id"], "name": r["name"], "state": r["state"], "technology": r["technology"],
             "nameplate_mw": float(r["nameplate_mw"]), "net_summer_mw": num(r["net_summer_mw"]), "operating_year": r["operating_year"],
             "month": vint[0], "table": TABLES[0], "read": r["retrieved_at"]} for _, r in d.iterrows()]
    label = pd.Period(vint[0], "M").strftime("%B %Y")
    added = years[0] if years else None
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "where": where, "label": label, "word": word, "eia": eia, "added": added,
                  "asks": (f"How many MW of {word} generators that began operating in {added} were operating in {where} in {label} (EIA-860M's latest "
                           "month held)?" if added else
                           f"How many MW of {word} generators were operating in {where} in {label} (EIA-860M's latest month held)?")}


def numbers(rows):
    mw = sum(r["nameplate_mw"] for r in rows)
    ns = [r["net_summer_mw"] for r in rows if r["net_summer_mw"] is not None]
    return {"month": rows[0]["month"], "generators": len(rows), "nameplate_mw": round(mw, 6), "net_summer_mw": round(sum(ns), 6),
            "with_net_summer": len(ns), "largest_mw": max(r["nameplate_mw"] for r in rows)}


def card(rows, meta, n):
    summer = (f"; {fmt(n['net_summer_mw'], 0)} MW net in summer" if n["with_net_summer"] == n["generators"]
              else f"; {fmt(n['net_summer_mw'], 0)} MW net in summer for the {n['with_net_summer']} that state it")
    sub = (f"In {meta['label']}, {fmt(n['nameplate_mw'], 0)} MW of {meta['word']} generating capacity (nameplate) was operating in {meta['where']}, "
           f"{fmt(n['generators'], 0)} generators EIA-860M lists{summer}")
    if meta.get("added"):      # session 23020: what began operating in the year named and still operates
        sub = (f"{fmt(n['nameplate_mw'], 0)} MW of {meta['word']} generating capacity (nameplate) in {meta['where']} began operating in {meta['added']} and "
               f"was still operating in {meta['label']}, {fmt(n['generators'], 0)} generators EIA-860M lists{summer}")
    why = (f"EIA's Preliminary Monthly Electric Generator Inventory (EIA-860M), the operating generators of its latest month held, EIA's technologies "
           f"{', '.join(meta['eia'])}: nameplate MW summed, and the net summer capacity EIA lists for each. Generators under 1 MW (most rooftop "
           "solar among them) are not in EIA-860M."
           + (f" Only those whose operating year is {meta['added']}: a generator that began operating that year and has retired since is not in this "
              "month's list, so the figure is what was added and still runs; a unit added at an older plant carries its own year."
              if meta.get("added") else ""))
    by = {}
    for r in rows:
        by[r["operating_year"]] = by.get(r["operating_year"], 0.0) + r["nameplate_mw"]
    ys = sorted(by)
    chart = {"kind": "bars_free", "x": ys, "x_label": f"Year each generator began operating, {meta['where']}",
             "series": [{"name": "Nameplate MW still operating", "type": "bar", "unit": "MW", "values": [round(by[y], 1) for y in ys]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['word'].capitalize()} operating, {meta['where']}", meta["label"], f"{fmt(n['nameplate_mw'], 0)} MW",
                                 "net in summer", f"{fmt(n['net_summer_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, capacity_by_technology). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("generators=%%d" %% len(d))
print("nameplate_mw=%%.3f" %% d["nameplate_mw"].sum())
print("net_summer_mw=%%.3f" %% d["net_summer_mw"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, capacity_by_technology: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring nameplate_mw net_summer_mw, replace force",
        'display "generators=" _N',
        "egen mw = total(nameplate_mw)",
        "egen ns = total(net_summer_mw)",
        'display "nameplate_mw=" %14.3f mw[1]',
        'display "net_summer_mw=" %14.3f ns[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + (" or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")


# chain 910 (the second twenty, m11): "at the end of each of the last five years" was given the latest month; EIA-860M is held for
# its latest month only, so a run of year-ends is not this card's figure
AVOID = tuple(globals().get("AVOID", ())) + ("at the end of each", "end of each year", "each of the last", "each year", "year by year", "by year", "year-end", "year end")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How many MW of solar generators were operating in Texas in the latest month EIA-860M lists?'


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"summers?",)      # net summer capacity is one of its figures


# chain 910 (session 23019, the second thirty's d08): "which county in Texas has the most" was given the state's total
AVOID = tuple(globals().get("AVOID", ())) + (" county", " counties", " city ", " cities", " utility ", " utilities", "zip code")


# chain 910 (session 23020): side by side (engine.side_by_side). The technologies are this answer's interchangeable entities ("solar ...,
# against wind"); the states are the battery card's. The one number they are compared on is the nameplate MW
SIDES = (("solar",), ("wind",), ("nuclear",), ("coal",), ("natural gas", "gas"), ("hydro", "hydroelectric"), ("geothermal",))


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    what = (f"Generating capacity that began operating in {meta['added']} and was still operating in {meta['label']}, {meta['where']}" if meta.get("added")
            else f"Generating capacity operating in {meta['label']}, {meta['where']}")
    return ("nameplate_mw", what, "MW", 0)


# chain 910 (session 23023, the third thirty's x07): "which three states have the most solar capacity" was given the country's total
AVOID = tuple(globals().get("AVOID", ())) + ("which state", "what state", "which states", "what states", "states have", "state has the most",
                                             "top state", "by state", "three states", "five states", "ten states", "rank", "leading state")


# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against
# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)
YEAR_SIDES = True


# chain 910 (session 23115, the twelfth thirty's nc01, a growth investor's "How many GW of utility-scale solar did the US add in 2025, against
# 2024?", given no answer): "GW" is a unit of capacity as "gigawatt" is, and "add" asks what began operating as "added" does
MATCH = [MATCH[0], tuple(MATCH[1]) + (" gw ", " gws ")]
ADDED = tuple(ADDED) + (" add ", " adds ", " adding ")
# a question asked in GW is given the nameplate figure in GW beside its MW, to one decimal
GW_ASKED = re.compile(r"\bgws?\b|\bgigawatts?\b", re.I)
_compute_115 = compute
_card_115 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_115(in_dir, question)
    meta["gw"] = bool(GW_ASKED.search(question or ""))
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_115(rows, meta, n)
    if meta.get("gw"):
        mw = f"{fmt(n['nameplate_mw'], 0)} MW"
        if mw in out["subtitle"]:
            out["subtitle"] = out["subtitle"].replace(mw, f"{mw} ({fmt(n['nameplate_mw'] / 1000, 1)} GW)", 1)
    return out
