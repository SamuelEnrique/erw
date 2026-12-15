"""Research answer: how long projects took from interconnection request to operation, one grid against another.

Chain 910 (14 December 2026, the thirty's v03, a developer's question). The same table and the same figure as the
one-grid answer (interconnection_time: Berkeley Lab's Queued Up data file, 2026 edition, through 2025, as the warehouse
holds it in interconnection_durations; every project that reached operation with both dates; months from request to
operation), for two or three of the grids it reads (CAISO, ERCOT, the Southwest Power Pool, Berkeley Lab's non-ISO West
or Southeast), set side by side: the same fuel if one is named, the same years of operation (a year named, else the five
latest in the file). The median and the quartiles are of the projects, not weighted by MW, and a grid with fewer than
five such projects is not compared. Projects that withdrew or still wait are not in the table, so the figures describe
the projects that finished, not the wait of a request made today; and a difference between two grids' medians says how
their finished projects differed, not why. The one-grid answer keeps every question that names one grid.
"""

import os
import re

import pandas as pd

import q_interconnection_time as one
from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "interconnection_time_grids"
TITLE = "FROM INTERCONNECTION REQUEST TO OPERATION, GRID AGAINST GRID"
ASKS = ("How long did projects take from interconnection request to commercial operation in one grid against another (CAISO, ERCOT, the Southwest "
        "Power Pool, the non-ISO West or Southeast; a fuel and a year of operation if named, else the five latest years)?")
EXAMPLE = "How long did solar projects take from interconnection request to operation in ERCOT against CAISO?"
# three groups, one more than the one-grid answer: a question that sets one grid against another
MATCH = [("interconnect", "queue") + one.CONNECT_WORDS,      # session 23052: a developer's plain words for the same wait
         ("how long", "time", "months", "years", "median", "duration", "wait", "delay"),
         (" against ", " versus ", " vs ", "compared", "compare ", " than in ",
          # chain 910 (session 23097, the eleventh thirty's ma06, "Did battery projects that reached operation in 2025 wait longer to connect
          # in CAISO or in ERCOT?", taken by the one-grid answer and refused for naming two grids): two grids joined by "or" set one against
          # the other. Only the pair itself is a word here, so that a question naming one grid ("did ERCOT's projects wait longer in 2025")
          # stays with the one-grid answer
          ) + tuple(f" {a} or {j}{b} " for g1, w1 in one.GRIDS.items() for g2, w2 in one.GRIDS.items() if g1 != g2
                    for a in w1 for b in w2 for j in ("", "in ", "the "))]
AVOID = ("price", "cost", "fee", "withdraw", "how many projects", "number of projects", "capacity in", "forecast", "longest", "shortest", "fastest", "slowest",
         "maximum", "minimum", "quickest", "rules", "share ") + one.LOADS
PLACES = set(one.PLACES)
COVERS = set(one.COVERS)
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["interconnection_durations"]
CSV_NAME = "erw_2026_research_interconnection_time_grids.csv"
WORDS = {"CAISO": "CAISO", "ERCOT": "ERCOT", "SPP": "the Southwest Power Pool", "West": "the West outside the ISOs", "Southeast": "the Southeast"}


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    found = [(min(q.find(f" {w} ") for w in words if f" {w} " in q), g) for g, words in one.GRIDS.items() if any(f" {w} " in q for w in words)]
    grids = [g for _, g in sorted(found)]      # in the order the question names them
    if len(grids) < 2:
        raise NoData("the question names fewer than two grids this answer reads (CAISO, ERCOT, the Southwest Power Pool, the West or the Southeast); "
                     "the one-grid answer reads one")
    if len(grids) > 3:
        raise NoData("the question names more than three grids; this answer sets two or three side by side")
    # chain 910 (the twenty near neighbours, n08): "how long do projects wait today" asks the wait of a request made now, which the table
    # of finished projects does not hold; the finished projects' time is not given in its place
    now = re.search(r"\b(today|now|currently|at present|right now|these days|this year|will)\b", q)
    if now:
        raise NoData(f"the question asks about {now.group(1)}; the table holds the projects that finished, to the end of 2025, and how long a request made "
                     "today waits is not held (ask how long the projects that reached operation took)")
    fuels = sorted({v for k, v in one.FUELS.items() if f" {k} " in q or f" {k}s " in q})
    other = [w for w in ("hydro", "geothermal", "coal", "nuclear", "biomass", "hydrogen", " oil ", "offshore") if w in q]
    if other:
        raise NoData(f"the question names {other[0].strip()}; this answer reads solar, wind, gas and battery projects, or all")
    if len(fuels) > 1:
        raise NoData("the question names more than one fuel; this answer reads one, or all")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year of operation, or the five latest")
    return grids, (fuels[0] if fuels else None), (int(years[0]) if years else None)


def compute(in_dir=None, question=None):
    grids, fuel, year = read_question(question)
    d = read_table("interconnection_durations", in_dir)
    if d.empty:
        raise NoData("no project rows")
    oy = d["operation_year"].astype(int)
    last = int(oy.max())
    if year and not (int(oy.min()) <= year <= last):
        raise NoData(f"the file holds years of operation from {int(oy.min())} to {last}, not {year}")
    span = (year, year) if year else (last - 4, last)
    when = f"in {span[0]}" if span[0] == span[1] else f"in {span[0]} to {span[1]}"
    rows = []
    for grid in grids:
        g = d[(d["grid"] == grid) & oy.between(*span)]
        if fuel:
            g = g[g["fuel"] == fuel]
        if len(g) < 5:
            raise NoData(f"fewer than five {fuel.lower() + ' ' if fuel else ''}projects in {WORDS[grid]} reached operation {when}: {len(g)}; that grid is not compared")
        rows += [{"entity": r["entity_id"], "name": r["name"], "grid": grid, "fuel": r["fuel"], "mw": float(r["capacity_mw"]) if str(r["capacity_mw"]).strip() else None,
                  "request_date": r["request_date"], "operation_date": r["operation_date"], "operation_year": int(r["operation_year"]),
                  "months": float(r["months_to_operation"]), "table": TABLES[0], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    kind = "the year named" if year else "no year was named: the five latest years of operation in the file"
    what = f"{fuel.lower()} projects" if fuel else "projects"
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "grids": grids, "fuel": fuel, "when": when, "kind": kind, "what": what,
                  "asks": f"How long did {what} that reached operation {when} take from interconnection request to operation in "
                          + " against ".join(WORDS[g] for g in grids) + f"? ({kind})"}


def numbers(rows):
    n, med = {}, {}
    for grid in dict.fromkeys(r["grid"] for r in rows):      # in the order of the rows, which is the question's
        m = pd.Series([r["months"] for r in rows if r["grid"] == grid])
        k = grid.lower()
        med[grid] = float(m.median())
        n[f"{k}_projects"] = int(len(m))
        n[f"{k}_median_months"] = round(med[grid], 6)
        n[f"{k}_p25_months"] = round(float(m.quantile(0.25)), 6)
        n[f"{k}_p75_months"] = round(float(m.quantile(0.75)), 6)
    n["longest_median_grid"], n["shortest_median_grid"] = max(med, key=med.get), min(med, key=med.get)
    n["medians_apart_months"] = round(max(med.values()) - min(med.values()), 6)
    return n


def card(rows, meta, n):
    grids = meta["grids"]
    each = [f"{fmt(n[g.lower() + '_median_months'], 1)} months in {WORDS[g]} ({fmt(n[g.lower() + '_projects'], 0)} projects)" for g in grids]
    sub = (f"{meta['what'][0].upper() + meta['what'][1:]} that reached commercial operation {meta['when']} took a median "
           + ", ".join(each[:-1]) + " and " + each[-1] + " from interconnection request to operation")
    # chain 910 (session 23097, the eleventh thirty's ma06, "... wait longer to connect in CAISO or in ERCOT?"): the first sentence says which
    # grid's median was the longer, and by how much, as the question asks; the paragraph said only how far apart the medians are
    if n["medians_apart_months"] > 0:
        sub += (f"; the median in {WORDS[n['longest_median_grid']]} was {fmt(n['medians_apart_months'], 1)} months longer than in "
                f"{WORDS[n['shortest_median_grid']]}")
    why = ("Half of each grid's projects took between: " + "; ".join(f"{WORDS[g]} {fmt(n[g.lower() + '_p25_months'], 1)} and {fmt(n[g.lower() + '_p75_months'], 1)} months" for g in grids)
           + f". The medians are {fmt(n['medians_apart_months'], 1)} months apart. Berkeley Lab's Queued Up data file (2026 edition, through 2025), the projects of each "
           f"region that reached operation {meta['when']} ({meta['kind']}){', fuel ' + meta['fuel'] if meta['fuel'] else ''}: the months from request to operation "
           "of each project, their median and quartiles, not weighted by MW. Projects that withdrew or still wait are not counted, so this is the time the "
           "finished projects took, not the wait of a request made today, and the difference between two grids says how their finished projects differed, not why.")
    chart = {"kind": "bars_free", "x": [WORDS[g] for g in grids], "x_label": f"Grid, {meta['what']} that reached operation {meta['when']}",
             "series": [{"name": "Median months from request to operation", "type": "bar", "unit": "months", "values": [round(n[g.lower() + "_median_months"], 1) for g in grids]},
                        {"name": "A quarter took less than, months", "type": "bar", "unit": "months", "values": [round(n[g.lower() + "_p25_months"], 1) for g in grids]},
                        {"name": "A quarter took more than, months", "type": "bar", "unit": "months", "values": [round(n[g.lower() + "_p75_months"], 1) for g in grids]}],
             "y_left_label": "months", "decimals": 0}
    a, b = n["shortest_median_grid"], n["longest_median_grid"]
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Median months, request to operation", WORDS[a], fmt(n[a.lower() + "_median_months"], 1), WORDS[b], fmt(n[b.lower() + "_median_months"], 1), "months"),
                         callout("Projects counted", WORDS[a], fmt(n[a.lower() + "_projects"], 0), WORDS[b], fmt(n[b.lower() + "_projects"], 0), "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, interconnection_time_grids). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
med = {}
for grid, x in d.groupby("grid", sort=False):
    k = grid.lower()
    med[grid] = x["months"].median()
    print("%%s_projects=%%d" %% (k, len(x)))
    print("%%s_median_months=%%.6f" %% (k, med[grid]))
    print("%%s_p25_months=%%.6f" %% (k, x["months"].quantile(0.25)))
    print("%%s_p75_months=%%.6f" %% (k, x["months"].quantile(0.75)))
print("medians_apart_months=%%.6f" %% (max(med.values()) - min(med.values())))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, interconnection_time_grids: reproduces the card's numbers from its CSV",
        "* Stata's default percentile rule differs from the linear rule the card uses when a quartile falls between two projects",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring months, replace force",
        "collapse (count) projects = months (median) median_months = months (p25) p25_months = months (p75) p75_months = months, by(grid)",
        "format median_months p25_months p75_months %12.6f",
        "list grid projects median_months p25_months p75_months, noobs",
        "quietly summarize median_months",
        'display "medians_apart_months=" %12.6f r(max) - r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)
