"""Research answer: the MW of battery storage operating at the end of each of the last years, in the United States or in one grid's balancing area.

Chain 910 (session 23011, the thirty's i01). The ERW's storage build-out table (storage_buildout_monthly, variable
battery_operating_mw, docs/methods/storage_buildout.md): nameplate MW of the batteries in EIA's operating inventory at each
month's end, for the United States (us:total) and for the balancing areas of ERCOT, CAISO and SPP as EIA-860M codes them. The
table rebuilds every month from one EIA-860M inventory, its latest: a unit counts from its first operating month to the
month before it retired, and retired batteries are in it from EIA's retired lists, so a year-end is not the survivors
alone. It is still not EIA's inventory as published at that year-end: a unit's MW is its present MW in every month it
operated, and a unit reported late to EIA is dated back when it appears, so the newest months can grow. The question names
the area (the United States when none) and the years: "the last five years" reads the five latest Decembers held; years
named are read as named; "since 2020" reads each December from 2020. A December not held is refused, never filled; the
year in progress is given as the latest month held and said to be no year-end. States are not in this table.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "battery_fleet_years"
TITLE = "BATTERY STORAGE OPERATING AT EACH YEAR'S END"
ASKS = ("How many MW of battery storage were operating in the United States (or in ERCOT's, CAISO's or SPP's balancing area) at the end of each "
        "of the last five years?")
EXAMPLE = "How many MW of battery storage were operating in the United States at the end of each of the last five years?"
# three groups: the latest-month answer (battery_capacity) holds the first two, and a run of year-ends is not its one month
MATCH = [("batter", "battery storage", "energy storage"),
         ("mw", "megawatt", "gigawatt", " gw ", "capacity", "operating", "installed", "how much", "how many", "fleet", "in operation"),
         ("end of each", "each year", "each of the last", "each of the past", "year by year", "year-by-year", "end of every", "every year", "by year",
          "at the end of the last", "at the end of the past", "each december", "year-ends", "year ends",
          # session 23080 (the ninth thirty's kd03, and the sixty's i10): one year-end named is read here too; the latest-month answer
          # refuses it and says that the year-ends are held
          " end of 19", " end of 20", " year-end 19", " year-end 20", " year end 19", " year end 20")]
AVOID = ("earn", "revenue", "premium", "spread", "price", "evening", " peak", "carbon", "co2", "queue", "planned", "forecast", "discharg", "cost",
         " or more", " or larger", "at least ", "larger than", "bigger than", "greater than", "smaller than", "less than")
PLACES = {"ercot", "caiso", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True      # "over the last five years", "since 2020": each year-end of the span
TABLES = ["storage_buildout_monthly"]
VARIABLE = "battery_operating_mw"
# the entities read: the United States and the three public grids' balancing areas; no other entity's row is read
AREAS = {"us": ("us:total", "the United States"), "ercot": ("iso:ercot", "ERCOT's balancing area"), "caiso": ("iso:caiso", "CAISO's balancing area"),
         "spp": ("iso:spp", "SPP's balancing area")}
COUNT = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}
ADDED = (" added ", " adds ", " add ", " new ", " came online ", " come online ", " began operating ", " begun operating ", " commissioned ",
         " brought online ", " built ", " additions ", " retired ", " retirements ")
CSV_NAME = "erw_2026_research_battery_fleet_years.csv"


def read_question(question):
    """(area key, the years named or None, how the years are read, the count of years): from the question's words, or NoData."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    areas = [a for a, ws in (("ercot", (" ercot ",)), ("caiso", (" caiso ",)), ("spp", (" spp ", " southwest power pool "))) if any(w in q for w in ws)]
    if len(areas) > 1:
        raise NoData("the question names more than one grid; this answer reads one area, or the United States")
    if re.search(r"\b(?:each|every|which|what|by|per|top|leading) states?\b|\bstates? (?:with|ranked|by)\b|\bstate by state\b", q):
        raise NoData("the storage build-out table holds the United States and grids' balancing areas, not states; the MW operating in a state is "
                     "held for EIA-860M's latest month only")
    if " outside " in q or " not in " in q:
        raise NoData("this answer reads the United States or one grid's balancing area, not what lies outside one")
    if any(w in q for w in ADDED):
        # chain 910 (session 23045, the sixth thirty's hd01): the refusal names the answer that is held for one year of first operation
        raise NoData("this answer gives the MW operating at each year's end, not what was added or retired in a year; the change between two "
                     "year-ends is net of retirements. Held, for one year named: the battery generators that began operating in that year and "
                     "still operate (\"How many MW of battery storage that began operating in 2025 were operating in the United States?\")")
    if re.search(r"\b(mwh|gwh|energy capacity|duration|hours of storage)\b", q):
        raise NoData("this answer gives nameplate MW at each year's end; the MWh at each year's end is in storage_buildout_monthly "
                     "(battery_operating_mwh) but is not given here")
    if re.search(r"\b(pumped|hydro|flywheel|compressed air|thermal storage)\b", q):
        raise NoData("the table counts batteries only (EIA's technology Batteries); pumped hydro, flywheels and other storage are not in it")
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    words = "|".join(COUNT)
    m = re.search(rf"\b(?:last|past|previous|latest) (\d+|{words}) (?:whole |full |calendar |complete )*(?:years?|year ends)\b", q)
    if years and m:
        raise NoData("the question names years and a count of years; this answer reads one or the other")
    loose = re.search(r"\b(?:last|past|previous|latest) (\w+) (?:whole |full |calendar |complete )*(?:years|year ends)\b", q)
    if loose and not m:      # "the last twenty years", "the last few years": a count this answer cannot read is not taken as five
        raise NoData(f'"the last {loose.group(1)} years" is not a count of years this answer reads; it reads a number from two to twelve, or years named')
    since = re.search(r"\bsince (?:the (?:start|beginning|end) of )?((?:19|20)\d\d)\b", q)
    between = re.search(r"\b(?:from|between) ((?:19|20)\d\d) (?:to|and|through|until) ((?:19|20)\d\d)\b|\b((?:19|20)\d\d) (?:to|through) ((?:19|20)\d\d)\b", q)
    if since:
        if len(years) != 1:
            raise NoData("the question names a year since and another; this answer reads one span")
        return (areas[0] if areas else "us"), years, "since", None
    if between and len(years) == 2:
        return (areas[0] if areas else "us"), list(range(years[0], years[1] + 1)), "named", None
    if years:
        return (areas[0] if areas else "us"), years, "named", None
    count = (int(m.group(1)) if m.group(1).isdigit() else COUNT[m.group(1)]) if m else 5
    return (areas[0] if areas else "us"), None, "count" if m else "default", count


def label(month):
    return pd.Period(month, "M").strftime("%B %Y")


def compute(in_dir=None, question=None):
    area, years, how, count = read_question(question)
    entity, where = AREAS[area]
    d = read_table("storage_buildout_monthly", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == entity) & (c["variable"] == VARIABLE))
    if d.empty:
        raise NoData(f"no rows of {VARIABLE} for {where}")
    if d.duplicated(["ts_utc"]).any():
        raise NoData("the table holds more than one row for a month; it is not read")
    by = {r["ts_utc"][:7]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    first, latest = min(by), max(by)
    ends = sorted(int(mo[:4]) for mo in by if mo[5:7] == "12")
    if not ends:
        raise NoData(f"the table holds no December for {where}; it runs from {label(first)} to {label(latest)}")
    held = f"the table holds the year-ends of {ends[0]} to {ends[-1]}, and its latest month is {label(latest)}"
    if how == "since":
        if years[0] > ends[-1]:
            raise NoData(f"no year-end from {years[0]} is held; {held}")
        want, kind = list(range(years[0], ends[-1] + 1)), f"each year-end from {years[0]} to the latest held"
    elif how == "named":
        want, kind = years, "the year-ends named"
    else:
        if not 1 <= count <= len(ends):
            raise NoData(f"{count} year-ends were asked; {held}")
        want = ends[-count:]
        kind = (f"the {count} latest year-ends held" if how == "count" else "no count of years was named: the five latest year-ends held")
    gone = [y for y in want if f"{y}-12" not in by]
    if gone:
        raise NoData((f"the Decembers of {', '.join(str(y) for y in gone)} are not held for {where}, so those year-ends are" if len(gone) > 1 else
                      f"December {gone[0]} is not held for {where}, so that year-end is") + f" not given; {held}")
    rows = [{"year": y, "month": f"{y}-12", "kind": "year-end", "area": where, "entity": entity, "battery_operating_mw": by[f"{y}-12"][0],
             "table": TABLES[0], "read": by[f"{y}-12"][1]} for y in want]
    # the year in progress: given as the latest month held, and said to be no year-end, when the run reaches the latest December held
    if want[-1] == ends[-1] and latest > f"{ends[-1]}-12":
        rows.append({"year": int(latest[:4]), "month": latest, "kind": "latest month held", "area": where, "entity": entity,
                     "battery_operating_mw": by[latest][0], "table": TABLES[0], "read": by[latest][1]})
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "where": where, "kind": kind, "inventory": label(latest),
                  "asks": (f"How many MW of battery storage were operating in {where} at the end of "
                           + (f"each year from {want[0]} to {want[-1]}" if len(want) > 1 and want == list(range(want[0], want[-1] + 1))
                              else ", ".join(str(y) for y in want))
                           + f"? ({kind}; rebuilt from EIA-860M's {label(latest)} inventory)")}


def numbers(rows):
    ends = sorted((r for r in rows if r["kind"] == "year-end"), key=lambda r: r["year"])
    late = [r for r in rows if r["kind"] == "latest month held"]
    a, b = ends[0], ends[-1]
    n = {"year_ends": len(ends), "first_year": a["year"], "first_mw": round(a["battery_operating_mw"], 4), "last_year": b["year"],
         "last_mw": round(b["battery_operating_mw"], 4), "change_mw": round(b["battery_operating_mw"] - a["battery_operating_mw"], 4),
         "times": round(b["battery_operating_mw"] / a["battery_operating_mw"], 6) if a["battery_operating_mw"] > 0 else None}
    for r in ends:
        n[f"mw_{r['year']}"] = round(r["battery_operating_mw"], 4)
    if late:
        n["latest_month"], n["latest_mw"] = late[0]["month"], round(late[0]["battery_operating_mw"], 4)
    return n


def card(rows, meta, n):
    ends = sorted((r for r in rows if r["kind"] == "year-end"), key=lambda r: r["year"])
    where = meta["where"]
    late = f"; in {label(n['latest_month'])}, the latest month held, it was {fmt(n['latest_mw'], 0)} MW" if "latest_mw" in n else ""
    if n["year_ends"] == 1:
        sub = f"Battery storage operating in {where} was {fmt(n['last_mw'], 0)} MW at the end of {n['last_year']}{late}"
    else:
        way = "rose" if n["change_mw"] > 0 else "fell" if n["change_mw"] < 0 else "held level"
        sub = (f"Battery storage operating in {where} {way} from {fmt(n['first_mw'], 0)} MW at the end of {n['first_year']} to "
               f"{fmt(n['last_mw'], 0)} MW at the end of {n['last_year']}{late}")
    each = "; ".join(f"{r['year']} {fmt(n['mw_' + str(r['year'])], 0)}" for r in ends)
    times = (f" The end of {n['last_year']} is {fmt(n['times'], 1)} times the end of {n['first_year']}." if n["times"] is not None and n["year_ends"] > 1 else "")
    going = (f" {label(n['latest_month'])[-4:]} has not ended in the table: {label(n['latest_month'])} is its latest month, not a year-end."
             if "latest_mw" in n else "")
    area = ("" if ends[0]["entity"] == "us:total" else " The area is the grid's balancing authority code in EIA-860M, not a state's border.")
    why = (f"MW at each year's end, {where}: {each} (nameplate MW of the batteries in EIA's operating inventory, plants of 1 MW and above).{times} "
           f"From the ERW's storage build-out table (storage_buildout_monthly, variable {VARIABLE}, entity {ends[0]['entity']}; "
           f"docs/methods/storage_buildout.md), which rebuilds each month's fleet from one EIA-860M inventory, that of {meta['inventory']}: a unit counts "
           "from its first operating month to the month before it retired, retired batteries included from EIA's retired lists, and a value is the fleet "
           "at the month's end, so December is the year's end. These are not EIA's inventories as published at each year-end: a unit's MW is its present "
           "MW in every month it operated, and a unit reported late to EIA is dated back to its first month when it appears, so the newest months can "
           f"still grow.{going}{area} Left out: batteries behind a customer's meter "
           f"and plants under 1 MW, pumped hydro and other storage, and energy capacity in MWh. ({meta['kind'].capitalize()}.)")
    x = [str(r["year"]) for r in ends] + ([label(n["latest_month"]) + " (not a year-end)"] if "latest_mw" in n else [])
    values = [round(n["mw_" + str(r["year"])], 1) for r in ends] + ([round(n["latest_mw"], 1)] if "latest_mw" in n else [])
    chart = {"kind": "bars_free", "x": x, "x_label": f"End of year, {where}",
             "series": [{"name": "Battery storage operating, nameplate MW", "type": "bar", "unit": "MW", "values": values}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Battery storage operating", f"end of {n['first_year']}", f"{fmt(n['first_mw'], 0)} MW", f"end of {n['last_year']}",
                                 f"{fmt(n['last_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_fleet_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str})
ends = d[d["kind"] == "year-end"].sort_values("year").reset_index(drop=True)
late = d[d["kind"] == "latest month held"]
a, b = ends["battery_operating_mw"].iloc[0], ends["battery_operating_mw"].iloc[-1]
print("year_ends=%%d" %% len(ends))
print("first_year=%%d" %% ends["year"].iloc[0])
print("first_mw=%%.4f" %% a)
print("last_year=%%d" %% ends["year"].iloc[-1])
print("last_mw=%%.4f" %% b)
print("change_mw=%%.4f" %% (b - a))
if a > 0:
    print("times=%%.6f" %% (b / a))
for y, v in zip(ends["year"], ends["battery_operating_mw"]):
    print("mw_%%d=%%.4f" %% (y, v))
if len(late):
    print("latest_month=%%s" %% late["month"].iloc[0])
    print("latest_mw=%%.4f" %% late["battery_operating_mw"].iloc[0])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_fleet_years: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year battery_operating_mw, replace force",
        'list month battery_operating_mw if kind == "latest month held"',
        'keep if kind == "year-end"',
        "sort year",
        'display "year_ends=" _N',
        'display "first_year=" year[1]',
        'display "first_mw=" %14.4f battery_operating_mw[1]',
        'display "last_year=" year[_N]',
        'display "last_mw=" %14.4f battery_operating_mw[_N]',
        'display "change_mw=" %14.4f battery_operating_mw[_N] - battery_operating_mw[1]',
        'display "times=" %12.6f battery_operating_mw[_N] / battery_operating_mw[1]',
        "list year battery_operating_mw",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23019, the second thirty's w06): side by side (engine.side_by_side). The balancing areas are this answer's
# interchangeable entities (the United States is not: it holds them). The one number they are compared on is the MW operating at the
# latest year-end read; each side's own paragraph gives its other year-ends, and the engine refuses when the sides' years differ
SIDES = (("ercot",), ("caiso",), ("spp", "southwest power pool"))


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    return ("last_mw", f"Battery storage operating at the end of {n['last_year']}", "MW", 0)
