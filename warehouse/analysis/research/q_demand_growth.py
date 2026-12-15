"""Research answer: how much a grid's average electricity demand grew from one whole year to another.

Chain 910 (15 December 2026, session 23073, the eighth thirty's jd04, "How fast did electricity demand grow in ERCOT from 2023 to 2025?",
picked by no answer). The ERW's derived table eia930_demand_growth (docs/methods/demand_growth.md, warehouse/derived/demand_growth.py):
EIA-930's hourly demand of each balancing authority (EIA's adjusted demand; the Lower 48's demand), an hour used when it is held, above
zero and within 25 percent of the median of the four hours around it, and a whole local year written as the mean MW of its used hours
(avg_demand_mw) when at least 95 percent of its hours are used. This answer reads that mean for ERCOT, CAISO, the Southwest Power Pool and
the Lower 48, for each whole year from the first year asked to the last, and gives the change in MW, in percent, and per year compounded.
The mean MW is the like figure across years: a leap year's extra day and a year's unused hours do not move it. Weather is not removed
(the method says so, and the card).

The period: two years named (the first and the last; the years between are in the file), "since" a year (to the latest whole year), the
last N years (the latest whole year against N years before it), one year with a word of change (against the year before), or no year
(the latest whole year against the year before, said so). The year in progress is not a whole year and is refused by name; so are a
month, a part of a year, the peak (the peak-demand answer reads one year's highest hour), a weather-adjusted figure and a forecast.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line

NAME = "demand_growth_years"
TITLE = "A GRID'S AVERAGE DEMAND, ONE WHOLE YEAR AGAINST ANOTHER"
ASKS = ("How much did the average hourly electricity demand of ERCOT, CAISO, the Southwest Power Pool or the Lower 48 grow from one whole "
        "year to another (2019 to the latest whole year held), in MW, in percent and per year compounded?")
EXAMPLE = "How fast did electricity demand grow in ERCOT from 2023 to 2025?"
CHANGE_WORDS = ("grow", "grew", "growth", "grown", "rise", "rose", "risen", "increase", "change", "climb", "fall", "fell", "fallen", "decline",
                "drop", "how fast", "how quickly", " up ", " down ", "against", "compared", "versus", " vs ", "than in")
MATCH = [("demand", " load ", "electricity use", "power use", "consumption", "usage"), CHANGE_WORDS,
         ("ercot", "texas", "caiso", "california", "spp", "southwest power pool", "lower 48", "lower forty", "united states", " u s ",
          " us ", "nation", "country")]
AVOID = ("large load", "large-load", "data center", "datacenter", "flat", "forecast", "projected", "expected", "will grow", "outlook", "next year",
         "batter", "curtail", "price", "queue", "capacity", "generation", "carbon", "co2", "emission", "hour of the day", "which hour", "what hour",
         "solar", "wind", "per capita", "per customer", "county", "counties", "state's", "which states", "by state", "each state", "per state",
         "the states", "what states")      # a state's demand is not held here ("the united states" is the Lower 48 and is read)
PLACES = {"ercot", "texas", "caiso", "california", "spp", "southwest power pool", "united states", "lower 48", "us", "nation", "country"}
COVERS = {"demand", "load"}
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True
TABLES = ["eia930_demand_growth"]
CSV_NAME = "erw_2026_research_demand_growth_years.csv"
GRIDS = {"ERCOT": ("eia930:ERCO", ("ercot", "texas")), "CAISO": ("eia930:CISO", ("caiso", "california")),
         "SPP": ("eia930:SWPP", ("spp", "southwest power pool")),
         "the Lower 48": ("eia930:US48", ("lower 48", "lower forty", "united states", " u s ", " us ", "nation", "country"))}
VARIABLES = ("avg_demand_mw", "hours_used", "hours_in_year")
NUMBER_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6}


def _words(question):
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "


def read_question(question):
    """(grids, period) where period is ("two", a, b), ("since", a), ("last", n), ("one", y) or ("none",)."""
    q = _words(question)
    if re.search(r" (peak|highest|maximum|record|lowest|minimum) ", q):
        raise NoData("the question asks for the peak; this answer gives the mean demand of whole years, and a year's highest hour is the peak-demand "
                     "answer's, asked for one year")
    if re.search(r" weather (adjusted|normali[sz]ed|corrected) | normal weather | weather out ", q):
        raise NoData("the question asks for demand with the weather taken out; the table holds what was metered, weather included, and no weather "
                     "adjustment")
    refuse_part_of_year(question, "whole years")
    month = re.search(r" (january|february|march|april|june|july|august|september|october|november|december) ", q)
    if month:
        raise NoData(f"the question names a month ({month.group(1)}); this answer reads whole years")
    if re.search(r" (so far|year to date|ytd|this year) ", q):
        raise NoData("the question asks for the year in progress; this answer reads whole years, and the year in progress is not one")
    grids = [g for g, (_, words) in GRIDS.items() if any(w in q for w in words)]
    if not grids:
        raise NoData("the question names no grid this answer reads (ERCOT, CAISO, the Southwest Power Pool or the Lower 48)")
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    last = re.search(r" (?:last|past) (\d+|two|three|four|five|six) years ", q)
    if len(years) > 2:
        raise NoData("the question names more than two years; this answer sets the last year asked against the first")
    if re.search(r" since ", q):
        if len(years) != 1:
            raise NoData("the question says since and names no one year to start from")
        return grids, ("since", years[0])
    if last:
        n = int(last.group(1)) if last.group(1).isdigit() else NUMBER_WORDS[last.group(1)]
        return grids, ("last", n)
    if len(years) == 2:
        return grids, ("two", years[0], years[1])
    if len(years) == 1:
        return grids, ("one", years[0])
    return grids, ("none",)


def compute(in_dir=None, question=None):
    grids, per = read_question(question)
    ents = {GRIDS[g][0]: g for g in grids}
    d = read_table(TABLES[0], in_dir, keep=lambda c: c["entity"].isin(list(ents)) & c["variable"].isin(VARIABLES) & (c["freq"] == "P1Y"))
    held = {}
    for r in d.itertuples(index=False):
        held.setdefault(ents[r.entity], {}).setdefault(int(r.ts_utc[:4]), {})[r.variable] = (float(r.value), r.retrieved_at)
    whole = {g: sorted(y for y, v in held.get(g, {}).items() if "avg_demand_mw" in v) for g in grids}
    for g in grids:
        if not whole[g]:
            raise NoData(f"the table holds no whole year of average demand for {g}")
    first_held, latest = max(w[0] for w in whole.values()), min(w[-1] for w in whole.values())
    kind = per[0]
    if kind == "two":
        a, b = per[1], per[2]
        said = f"{a} against {b}"
    elif kind == "since":
        a, b = per[1], latest
        said = f"since {a}: {a} to the latest whole year held, {b}"
    elif kind == "last":
        a, b = latest - per[1], latest
        said = f"the last {per[1]} years: {b} against {a}"
    elif kind == "one":
        a, b = per[1] - 1, per[1]
        said = f"{b} against the year before"
    else:
        a, b = latest - 1, latest
        said = f"no year was named: the latest whole year held, {b}, against the year before"
    if b > latest:
        raise NoData(f"{b} is not a whole year the table holds for {', '.join(grids)}; its whole years are {first_held} to {latest} (the year in "
                     "progress has year-to-date rows, which this answer does not read)")
    if a < first_held:
        raise NoData(f"{a} is before the table's first whole year, {first_held}; it holds {first_held} to {latest}")
    if a == b:
        raise NoData("the question sets a year against itself")
    rows = []
    for g in grids:
        for y in range(a, b + 1):
            v = held[g].get(y, {})
            if "avg_demand_mw" not in v:
                raise NoData(f"the table holds no average demand for {g} in {y} (a year is written when at least 95 percent of its hours are used)")
            rows.append({"grid": g, "entity": GRIDS[g][0], "year": y, "avg_demand_mw": v["avg_demand_mw"][0],
                         "hours_used": int(v["hours_used"][0]) if "hours_used" in v else "", "hours_in_year": int(v["hours_in_year"][0]) if "hours_in_year" in v else "",
                         "role": "first" if y == a else "last" if y == b else "between", "unit": "MW, the mean of the year's used hours",
                         "table": TABLES[0], "read": v["avg_demand_mw"][1]})
    asks = (f"How much did the average hourly demand of {' and '.join(grids)} change from {a} to {b}, in MW, in percent and per year compounded? "
            f"({said}; EIA-930's hourly demand as the ERW's demand-growth table reads it, weather not removed)")
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "asks": asks, "first": a, "last": b, "said": said, "grids": grids}


def numbers(rows):
    grids = list(dict.fromkeys(r["grid"] for r in rows))
    a = min(int(r["year"]) for r in rows)
    b = max(int(r["year"]) for r in rows)
    n = {"first_year": a, "last_year": b, "years_apart": b - a}
    for g in grids:
        k = "us48" if g == "the Lower 48" else g.lower()
        mw = {int(r["year"]): float(r["avg_demand_mw"]) for r in rows if r["grid"] == g}
        for y, v in sorted(mw.items()):
            n[f"{k}_{y}_mw"] = v
        n[f"{k}_change_mw"] = round(mw[b] - mw[a], 4)
        n[f"{k}_change_pct"] = round((mw[b] / mw[a] - 1) * 100, 4)
        n[f"{k}_per_year_pct"] = round(((mw[b] / mw[a]) ** (1 / (b - a)) - 1) * 100, 4)
    return n


def _key(g):
    return "us48" if g == "the Lower 48" else g.lower()


def card(rows, meta, n):
    a, b = meta["first"], meta["last"]
    parts = []
    for g in meta["grids"]:
        k = _key(g)
        ch = n[f"{k}_change_pct"]
        way = "grew" if ch > 0 else "fell" if ch < 0 else "held"
        parts.append(f"{g}'s average hourly demand {way} from {fmt(n[f'{k}_{a}_mw'], 0)} MW in {a} to {fmt(n[f'{k}_{b}_mw'], 0)} MW in {b}, "
                     f"{fmt(abs(ch), 1)}% {'up' if ch > 0 else 'down' if ch < 0 else ''}".rstrip()
                     + (f", {fmt(abs(n[f'{k}_per_year_pct']), 2)}% a year compounded" if b - a > 1 else ""))
    sub = "; ".join(parts)
    sub = sub[0].upper() + sub[1:]      # "The Lower 48's ..."
    short = [r for r in rows if r["hours_used"] != "" and r["hours_in_year"] != "" and int(r["hours_used"]) < int(r["hours_in_year"])]
    why = ("EIA's Hourly Electric Grid Monitor (Form EIA-930) as the ERW's demand-growth table reads it (eia930_demand_growth, "
           "docs/methods/demand_growth.md): EIA's adjusted hourly demand of the balancing authority (the Lower 48's demand), an hour used when it is "
           "held, above zero and within 25 percent of the median of the four hours around it, nothing filled, and each whole local year the mean MW "
           f"of its used hours ({meta['said']}). The mean is the like figure from year to year: a leap year's extra day and the hours not used do not "
           "move it. "
           + ("".join(f"{r['grid']} used {fmt(int(r['hours_used']), 0)} of {r['year']}'s {fmt(int(r['hours_in_year']), 0)} hours. " for r in short))
           + "Weather is not removed: a hot summer or a cold winter is in the year it fell in. Demand is what the grid served, not what was used "
           "behind the meter (rooftop solar lowers it at midday), and not who used it.")
    years = sorted({int(r["year"]) for r in rows})
    chart = {"kind": "lines", "x": [str(y) for y in years], "x_label": "Year (local standard time)",
             "series": [{"name": f"{g}, average hourly demand, MW", "type": "line", "unit": "MW",
                         "values": [next(float(r["avg_demand_mw"]) for r in rows if r["grid"] == g and int(r["year"]) == y) for y in years]}
                        for g in meta["grids"]],
             "y_left_label": "MW", "decimals": 0}
    g = meta["grids"][0]
    k = _key(g)
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{g}, average hourly demand", str(a), f"{fmt(n[f'{k}_{a}_mw'], 0)} MW", str(b), f"{fmt(n[f'{k}_{b}_mw'], 0)} MW",
                                 f"{fmt(n[f'{k}_change_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, demand_growth_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
a, b = int(d["year"].min()), int(d["year"].max())
print("first_year=%%d" %% a)
print("last_year=%%d" %% b)
print("years_apart=%%d" %% (b - a))
for grid, x in d.groupby("grid", sort=False):
    k = "us48" if grid == "the Lower 48" else grid.lower()
    mw = dict(zip(x["year"].astype(int), x["avg_demand_mw"].astype(float)))
    for y in sorted(mw):
        print("%%s_%%d_mw=%%.4f" %% (k, y, mw[y]))
    print("%%s_change_mw=%%.4f" %% (k, mw[b] - mw[a]))
    print("%%s_change_pct=%%.4f" %% (k, (mw[b] / mw[a] - 1) * 100))
    print("%%s_per_year_pct=%%.4f" %% (k, ((mw[b] / mw[a]) ** (1 / (b - a)) - 1) * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, demand_growth_years: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year avg_demand_mw, replace force",
        "bysort grid (year): gen double first_mw = avg_demand_mw[1]",
        "bysort grid (year): gen double last_mw = avg_demand_mw[_N]",
        "bysort grid (year): gen years_apart = year[_N] - year[1]",
        "gen double change_mw = last_mw - first_mw",
        "gen double change_pct = (last_mw / first_mw - 1) * 100",
        "gen double per_year_pct = ((last_mw / first_mw)^(1 / years_apart) - 1) * 100",
        "format change_mw change_pct per_year_pct %12.4f",
        "bysort grid (year): list grid year avg_demand_mw change_mw change_pct per_year_pct if _n == _N, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
