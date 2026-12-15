"""Research answer: in which whole year of a span a grid curtailed the most (or the least) wind or solar, and how much in each year.

Chain 910 (session 23078, the ninth thirty's ka08, a developer's question). "Which year since 2021 saw the most wind curtailment in the
Southwest Power Pool?" was taken at the pick by the curtailment-growth answer, which refused the year it named. The years are held: the
ERW's monthly curtailment table (iso_curtailment_monthly, built from CAISO's and SPP's own daily records by the curtailment method,
docs/methods/curtailment.md), curtailed_solar_mwh and curtailed_wind_mwh by month. A year is the sum of its twelve months and is read
only when every one of its months is held for every fuel read; no month is filled or scaled. The span is "since" a year (to the latest
whole year held), "the last N years" (the N latest whole years), two years named (the first and the last, every year between read), or,
with none named, the whole years held without a break up to the latest. A span with a year not held whole is refused by name, naming it.
The year in progress is not read. ERCOT's curtailment is not in this table.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line

NAME = "curtailment_years"
TITLE = "WIND AND SOLAR CURTAILED, YEAR BY YEAR"
ASKS = ("In which whole year of a span (since a year, the last N years, or from one year to another) did CAISO or the Southwest Power Pool "
        "curtail the most (or the least) wind, solar or both, and how much in each year?")
EXAMPLE = "Which year since 2021 saw the most wind curtailment in the Southwest Power Pool?"
YEAR_WORDS = ("which year", "what year", "which of the years", "year with the most", "year with the least", "year of the most", "worst year",
              "record year", "peak year", "biggest year", "largest year", "highest year", "lowest year", "each year", "every year",
              "year by year", "by year", "per year", "each of the years", "each whole year")
# session 23086 (the tenth thirty's la02, "Over the last five whole years, in which one did CAISO curtail the least wind?", given no
# answer): "which one" of the years named asks for the year as "which year" does
YEAR_WORDS = YEAR_WORDS + ("which one", "which of them", "which of those", "which of these")
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool"), YEAR_WORDS]
# a price, a battery or a CO2 rate is another answer's; an hour, a day or a month is the hours, days or yearly answer's; a change or a rise
# between years is the yearly and the growth answers'
AVOID = ("price", "forecast", "batter", " paid", " pay ", " cost", "dollar", "co2", "carbon", "emission", " hour", "hours", "which day", "what day",
         " days", "which month", "what month", "each month", "every month", "by month", "monthly", "share", "percent", " rise", " rose", " grow",
         " grew", "increase", "jump", "fastest", " change")
PLACES = {"caiso", "california", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True
TABLES = ["iso_curtailment_monthly"]
GRIDS = {"caiso:ISO": ("CAISO", (" caiso ", " california ")), "spp:SPP": ("the Southwest Power Pool", (" spp ", " southwest power pool "))}
NUMBER_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
MONTHS = ("january", "february", "march", "april", "june", "july", "august", "september", "october", "november", "december")
CSV_NAME = "erw_2026_research_curtailment_years.csv"


def _words(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "


def read_question(question):
    """(entity, fuels, period, least, each): period ("since", a), ("last", n), ("two", a, b) or ("none",)."""
    refuse_part_of_year(question, "whole years")
    q = _words(question)
    if re.search(r" (ercot|texas) ", q):
        raise NoData("the question names ERCOT, and no curtailment table is held for it (ERCOT publishes no figure of the wind or solar it curtailed)")
    month = re.search(r" (" + "|".join(MONTHS) + r") ", q)
    if month:
        raise NoData(f"the question names a month ({month.group(1)}); this answer reads whole years, and a month is the yearly answer's")
    if re.search(r" (so far|year to date|ytd|this year) ", q):
        raise NoData("the question asks for the year in progress; this answer reads whole years, and the year in progress is not one")
    grids = [e for e, (_, words) in GRIDS.items() if any(w in q for w in words)]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (CAISO or the Southwest Power Pool), or more than one")
    fuels = [f for f in ("solar", "wind") if f" {f} " in q]
    fuels = fuels if len(fuels) == 1 else ["solar", "wind"]
    least = bool(re.search(r" (least|fewest|lowest|smallest|minimum) ", q))
    each = bool(re.search(r" (each|every) (whole )?year | year by year | by year | per year | each of the years ", q))
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    last = re.search(r" (?:last|past) (\d+|" + "|".join(NUMBER_WORDS) + r") (?:whole )?years ", q)
    if len(years) > 2:
        raise NoData("the question names more than two years; this answer reads a span from one year to another")
    if " since " in q:
        if len(years) != 1:
            raise NoData("the question says since and names no one year to start from")
        return grids[0], fuels, ("since", years[0]), least, each
    if last:
        if years:
            raise NoData("the question names the last years and a year besides; this answer reads one span")
        n = int(last.group(1)) if last.group(1).isdigit() else NUMBER_WORDS[last.group(1)]
        return grids[0], fuels, ("last", n), least, each
    if len(years) == 2:
        return grids[0], fuels, ("two", years[0], years[1]), least, each
    if len(years) == 1:
        raise NoData(f"the question names one year ({years[0]}); this answer names the year with the most over a span (\"since 2021\", \"from 2021 "
                     "to 2025\", \"the last five years\"), and one year's curtailment is the yearly answer's (\"How much wind did the Southwest "
                     f"Power Pool curtail in {years[0]}?\")")
    return grids[0], fuels, ("none",), least, each


def compute(in_dir=None, question=None):
    ent, fuels, per, least, each = read_question(question)
    name = GRIDS[ent][0]
    what = " and ".join(reversed(fuels)) if len(fuels) == 2 else fuels[0]      # "wind and solar"
    vars_ = [f"curtailed_{f}_mwh" for f in fuels]
    d = read_table(TABLES[0], in_dir, keep=lambda c: (c["entity"] == ent) & c["variable"].isin(vars_))
    d = d[d["value"].astype(str).str.strip() != ""]
    if d.empty:
        raise NoData(f"no curtailment of {name} is held")
    months = {}
    for r in d.itertuples(index=False):
        months.setdefault(int(r.ts_utc[:4]), {}).setdefault(r.variable, {})[r.ts_utc[5:7]] = (float(r.value), r.retrieved_at)
    whole = sorted(y for y, v in months.items() if all(len(v.get(x, {})) == 12 for x in vars_))
    if not whole:
        raise NoData(f"no whole year of {name}'s {what} curtailment is held")
    latest = whole[-1]
    kind = per[0]
    if kind == "since":
        a, b, said = per[1], latest, f"since {per[1]}: {per[1]} to the latest whole year held, {latest}"
    elif kind == "last":
        a, b, said = latest - per[1] + 1, latest, f"the last {per[1]} whole years, {latest - per[1] + 1} to {latest}"
    elif kind == "two":
        a, b, said = per[1], per[2], f"{per[1]} to {per[2]}, the years named"
    else:
        a = latest
        while a - 1 in whole:
            a -= 1
        b, said = latest, f"no span was named: the whole years held without a break, {a} to {latest}"
    if b > latest:
        raise NoData(f"{b} is not a whole year held for {name}'s {what} curtailment; the latest whole year is {latest} (the year in progress is "
                     "not read)")
    if a < whole[0]:
        raise NoData(f"{a} is before the first whole year held for {name}'s {what} curtailment, {whole[0]}")
    if a >= b:
        raise NoData(f"the span holds one year ({b}); this answer compares the years of a span, and one year's curtailment is the yearly answer's")
    missing = [y for y in range(a, b + 1) if y not in whole]
    if missing:
        held = {y: min(len(months.get(y, {}).get(x, {})) for x in vars_) for y in missing}
        raise NoData(f"{name}'s {what} curtailment is not held for every month of " + ", ".join(f"{y} ({held[y]} of 12 months)" for y in missing)
                     + "; a year is read only when every one of its months is held, and no month is filled")
    rows = []
    for y in range(a, b + 1):
        row = {"grid": name, "year": y}
        for f, x in zip(fuels, vars_):
            row[f"{f}_mwh"] = round(sum(v for v, _ in months[y][x].values()), 6)
        row["mwh"] = round(sum(row[f"{f}_mwh"] for f in fuels), 6)
        row.update({"table": TABLES[0], "read": max(t for x in vars_ for _, t in months[y][x].values())})
        rows.append(row)
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "name": name, "what": what, "said": said, "first": a, "last": b, "least": least,
                  "each": each,
                  "asks": (f"In which whole year from {a} to {b} did {name} curtail the {'least' if least else 'most'} {what}, and how much in each "
                           f"year? ({said})")}


def numbers(rows):
    top = max(rows, key=lambda r: r["mwh"])
    low = min(rows, key=lambda r: r["mwh"])
    out = {"first_year": rows[0]["year"], "last_year": rows[-1]["year"], "years": len(rows), "top_year": top["year"],
           "top_year_mwh": top["mwh"], "low_year": low["year"], "low_year_mwh": low["mwh"], "total_mwh": round(sum(r["mwh"] for r in rows), 6)}
    for r in rows:
        out[f"mwh_{r['year']}"] = r["mwh"]
    return out


def card(rows, meta, n):
    name = meta["name"][0].upper() + meta["name"][1:]
    top = (n["top_year"], fmt(n["top_year_mwh"], 0))
    low = (n["low_year"], fmt(n["low_year_mwh"], 0))
    span = f"Of the whole years {n['first_year']} to {n['last_year']}"
    if meta["each"]:
        sub = (f"In each whole year from {n['first_year']} to {n['last_year']}, {meta['name']} curtailed {meta['what']}: "
               + "; ".join(f"{r['year']} {fmt(r['mwh'], 0)} MWh" for r in rows)
               + (f". The least was in {low[0]}, the most in {top[0]}" if meta["least"] else f". The most was in {top[0]}, the least in {low[0]}"))
    elif meta["least"]:
        sub = f"{span}, {meta['name']} curtailed the least {meta['what']} in {low[0]}: {low[1]} MWh; the most in {top[0]}, {top[1]} MWh"
    else:
        sub = f"{span}, {meta['name']} curtailed the most {meta['what']} in {top[0]}: {top[1]} MWh; the least in {low[0]}, {low[1]} MWh"
    why = (f"The ERW's monthly curtailment table, built from {meta['name']}'s own daily records by the curtailment method "
           f"({meta['tables'][0]['table']}): each year is the sum of its twelve months, and a year is read only when every one of its months is held, "
           f"so nothing is scaled or filled. The span is {meta['said']}; the year in progress is not read. "
           + ("" if meta["each"] else "By year, MWh: " + "; ".join(f"{r['year']} {fmt(r['mwh'], 0)}" for r in rows) + ". ")
           + f"{name}'s curtailment here is every kind it reports together; ERCOT's is not in this table.")
    chart = {"kind": "bars_free", "x": [str(r["year"]) for r in rows], "x_label": f"Year, {meta['name']}",
             "series": [{"name": f"Curtailed {meta['what']}, MWh", "type": "bar", "unit": "MWh", "values": [round(r["mwh"], 0) for r in rows]}],
             "y_left_label": "MWh", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{name}, curtailed {meta['what']}", f"most, {n['top_year']}", f"{fmt(n['top_year_mwh'], 0)} MWh",
                                 f"least, {n['low_year']}", f"{fmt(n['low_year_mwh'], 0)} MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("years=%%d" %% len(d))
print("first_year=%%d" %% d["year"].min())
print("last_year=%%d" %% d["year"].max())
print("top_year=%%d" %% d.loc[d["mwh"].idxmax(), "year"])
print("top_year_mwh=%%.3f" %% d["mwh"].max())
print("low_year=%%d" %% d.loc[d["mwh"].idxmin(), "year"])
print("low_year_mwh=%%.3f" %% d["mwh"].min())
print("total_mwh=%%.3f" %% d["mwh"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_years: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year mwh, replace force",
        "count",
        'display "years=" r(N)',
        "summarize mwh",
        'display "top_year_mwh=" %16.3f r(max)',
        'display "low_year_mwh=" %16.3f r(min)',
        'display "total_mwh=" %16.3f r(sum)',
    ])


SOURCE_PATH = os.path.abspath(__file__)
