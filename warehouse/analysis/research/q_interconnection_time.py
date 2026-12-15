"""Research answer: how long projects took from their interconnection request to commercial operation, in a grid.

Chain 840 (part D2, the sixty's d07, refused until now). Berkeley Lab's Queued Up data file (2026 edition, through 2025), as
the warehouse holds it (interconnection_durations): every project that reached operation with both dates, its months from
request to operation (days over 30.4375), its grid (Berkeley Lab's region), fuel and year of operation. The question names
the grid (CAISO, ERCOT, the Southwest Power Pool, or Berkeley Lab's non-ISO West or Southeast) and may name a fuel (solar,
wind, gas, battery storage) and a year of operation; with no year, the five latest years of operation in the file. The
median and the quartiles are of the projects, not weighted by MW. Projects that withdrew or are still waiting are not in
this table, so the figure describes the projects that finished, not the wait of a request made today.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "interconnection_time"
TITLE = "FROM INTERCONNECTION REQUEST TO OPERATION"
ASKS = ("How long did projects take from interconnection request to commercial operation in CAISO, ERCOT, the Southwest Power Pool, "
        "or the non-ISO West or Southeast (a fuel and a year of operation if named, else the five latest years)?")
# session 23052 (chain 910): a developer's plain words for the same wait reached no answer ("how long did wind projects wait to connect",
# "from request to operation", "the connection wait"), and "how many months did projects take" was kept out by "how many", which was
# there for the questions that count projects. The count's own words stay out; a question about a load's wait is another answer's
# (q_large_load_waits_stated), so a load or a data center named keeps a question from the three answers that read generation projects
CONNECT_WORDS = ("request to operation", "request to commercial operation", " to connect ", "connection wait", "connection time", " to get connected ",
                 "grid connection")
HOW_MANY = tuple(f"how many {x}" for x in ("projects", "requests", "applications", "generators", "plants", "mw", "megawatts", "gw", "gigawatts", "wind",
                                           "solar", "battery", "batteries", "storage", "gas", "nuclear", "hybrid", "interconnection", "queued", "active",
                                           "new", "are", "were", "have", "of")) + ("number of projects", "number of requests")
LOADS = ("large load", " load ", " loads ", "data center", "datacenter", "data centre", "data-center")
MATCH = [("interconnect", "queue") + CONNECT_WORDS, ("how long", "time", "months", "years", "median", "duration", "wait", "delay")]
AVOID = ("price", "cost", "fee", "withdraw", "capacity in", "forecast") + HOW_MANY + LOADS
PLACES = {"caiso", "california", "ercot", "texas", "spp", "southwest power pool", "west", "southeast"}
COVERS = {"delay", "how long", "wait"}
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["interconnection_durations"]
GRIDS = {"CAISO": ("caiso", "california"), "ERCOT": ("ercot", "texas"), "SPP": ("spp", "southwest power pool"), "West": ("west", "western"),
         "Southeast": ("southeast", "southeastern")}
FUELS = {"solar": "Solar", "wind": "Wind", "gas": "Gas", "battery": "Battery", "storage": "Battery"}
CSV_NAME = "erw_2026_research_interconnection_time.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    grids = [g for g, words in GRIDS.items() if any(f" {w} " in q for w in words)]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (CAISO, ERCOT, the Southwest Power Pool, the West or the Southeast), or more than one")
    fuels = sorted({v for k, v in FUELS.items() if f" {k} " in q or f" {k}s " in q})
    other = [w for w in ("hydro", "geothermal", "coal", "nuclear", "biomass", "hydrogen", " oil ", "offshore") if w in q]
    if other:      # chain 840 (window 2's row BW62)
        raise NoData(f"the question names {other[0].strip()}; this answer reads solar, wind, gas and battery projects, or all")
    if len(fuels) > 1:
        raise NoData("the question names more than one fuel; this answer reads one, or all")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    rng = re.search(r"\b((?:19|20)\d\d) to ((?:19|20)\d\d)\b", q)
    if len(years) == 2 and rng:      # chain 840 (window 2's row BW71): its own line's span, "2021 to 2025", read in compute
        return grids[0], (fuels[0] if fuels else None), (int(rng.group(1)), int(rng.group(2)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year of operation, or the five latest")
    return grids[0], (fuels[0] if fuels else None), (int(years[0]) if years else None)


def compute(in_dir=None, question=None):
    grid, fuel, year = read_question(question)
    d = read_table("interconnection_durations", in_dir)
    if d.empty:
        raise NoData("no project rows")
    last = int(d["operation_year"].astype(int).max())
    if isinstance(year, tuple):      # chain 840 (BW71): a span is read when it is the five latest years, the card's own
        if year != (last - 4, last):
            raise NoData(f"this answer reads one year of operation, or the five latest years in the file ({last - 4} to {last}), not {year[0]} to {year[1]}")
        year = None
    span = (year, year) if year else (last - 4, last)
    if year and not (int(d["operation_year"].astype(int).min()) <= year <= last):
        raise NoData(f"the file holds years of operation from {d['operation_year'].astype(int).min()} to {last}, not {year}")
    g = d[(d["grid"] == grid) & d["operation_year"].astype(int).between(*span)]
    hybrids = {}
    if fuel:
        # chain 910 (session 23035, the fourth thirty's fb04): "battery projects" is read as Berkeley Lab's fuel Battery alone; the projects that
        # name the fuel beside another (Solar+Battery) are not in the figure, and the card did not say so. They are counted and said
        mixed = g[(g["fuel"] != fuel) & g["fuel"].astype(str).str.split("+").apply(lambda parts: fuel in [p.strip() for p in parts])]
        hybrids = {str(k): int(v) for k, v in mixed["fuel"].value_counts().sort_index().items()}
        g = g[g["fuel"] == fuel]
    if len(g) < 5:
        # chain 910 (session 23076, the ninth thirty's ka01): the refusal says how many it found and the years that hold five or more, so
        # that the reader can ask again ("battery projects that came online in ERCOT in 2024": none in the file; 37 in 2025)
        a = d[(d["grid"] == grid) & ((d["fuel"] == fuel) if fuel else True)]
        five = a["operation_year"].astype(int).value_counts()
        five = sorted((int(y), int(n)) for y, n in five.items() if n >= 5)
        raise NoData(f"fewer than five {fuel.lower() + ' ' if fuel else ''}projects in {grid} reached operation in {span[0]}" + (f" to {span[1]}" if span[0] != span[1] else "")
                     + f" ({len(g)} in the file)"
                     + ("; the years of operation with five or more: " + ", ".join(f"{y} ({n})" for y, n in five) if five else
                        f"; no year of operation holds five or more {fuel.lower() + ' ' if fuel else ''}projects in {grid}"))
    rows = [{"entity": r["entity_id"], "name": r["name"], "grid": grid, "fuel": r["fuel"], "mw": float(r["capacity_mw"]) if str(r["capacity_mw"]).strip() else None,
             "request_date": r["request_date"], "operation_date": r["operation_date"], "operation_year": int(r["operation_year"]),
             "months": float(r["months_to_operation"]), "table": TABLES[0], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    when = f"in {span[0]}" if span[0] == span[1] else f"in {span[0]} to {span[1]}"
    kind = "the year named" if year else "no year was named: the five latest years of operation in the file"
    words = {"CAISO": "CAISO", "ERCOT": "ERCOT", "SPP": "the Southwest Power Pool", "West": "the West outside the ISOs", "Southeast": "the Southeast"}[grid]
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "grid": grid, "words": words, "fuel": fuel, "when": when, "kind": kind,
                  "hybrids": hybrids,
                  "asks": f"How long did {fuel.lower() + ' ' if fuel else ''}projects that reached operation {when} in {words} take from interconnection request to operation? ({kind})"}


def numbers(rows):
    m = pd.Series([r["months"] for r in rows])
    mw = [r["mw"] for r in rows if r["mw"] is not None]
    return {"projects": len(rows), "median_months": round(float(m.median()), 6), "p25_months": round(float(m.quantile(0.25)), 6),
            "p75_months": round(float(m.quantile(0.75)), 6), "mw": round(sum(mw), 6)}


def card(rows, meta, n):
    what = f"{meta['fuel'].lower()} projects" if meta["fuel"] else "projects"
    sub = (f"The {fmt(n['projects'], 0)} {what} that reached commercial operation {meta['when']} in {meta['words']} took a median "
           f"{fmt(n['median_months'], 1)} months ({fmt(n['median_months'] / 12, 1)} years) from interconnection request to operation; half took "
           f"between {fmt(n['p25_months'], 1)} and {fmt(n['p75_months'], 1)} months")
    why = (f"Berkeley Lab's Queued Up data file (2026 edition, through 2025), the projects in its region {meta['grid']} that reached operation "
           f"{meta['when']} ({meta['kind']}){', fuel ' + meta['fuel'] if meta['fuel'] else ''}: the months from request to operation of each, their "
           f"median and quartiles, not weighted by MW ({fmt(n['mw'], 0)} MW in all). Projects that withdrew or still wait are not counted, so this "
           "is the time the finished projects took, not the wait of a request made today.")
    if meta.get("hybrids"):      # session 23035: the projects that name the fuel beside another are not in the figure
        k = sum(meta["hybrids"].values())
        why += (f" Not counted: {fmt(k, 0)} more project{'s' if k != 1 else ''} that reached operation {meta['when']} in {meta['words']} and name "
                f"{meta['fuel'].lower()} beside another technology (" + ", ".join(f"{name} {v}" for name, v in meta["hybrids"].items())
                + f"); the figure is of Berkeley Lab's fuel {meta['fuel']} alone.")
    by = {}
    for r in rows:
        by.setdefault(r["operation_year"], []).append(r["months"])
    ys = sorted(by)
    chart = {"kind": "bars_free", "x": [str(y) for y in ys], "x_label": f"Year of operation, {meta['words']}",
             "series": [{"name": "Median months from request to operation", "type": "bar", "unit": "months",
                         "values": [round(float(pd.Series(by[y]).median()), 1) for y in ys]}],
             "y_left_label": "months", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['words'][0].upper() + meta['words'][1:]}, {what}", meta["when"], f"{fmt(n['median_months'], 1)} months, the median",
                                 "projects", fmt(n["projects"], 0))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, interconnection_time). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("projects=%%d" %% len(d))
print("median_months=%%.3f" %% d["months"].median())
print("p25_months=%%.3f" %% d["months"].quantile(0.25))
print("p75_months=%%.3f" %% d["months"].quantile(0.75))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, interconnection_time: reproduces the card's numbers from its CSV",
        "* Stata's centiles can differ from pandas' in the quartiles' last digits (another interpolation); the median is the same",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring months, replace force",
        'display "projects=" _N',
        "summarize months, detail",
        'display "median_months=" %9.3f r(p50)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW53, p09: the card gives the median, not an extreme)
AVOID = tuple(globals().get("AVOID", ())) + ("longest", "shortest", "fastest", "slowest", "maximum", "minimum", "quickest")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How long did projects take from interconnection request to commercial operation in ERCOT?'


# chain 910 (session 23021, the fifth twenty's e14): "the projects that entered the queue in 2019 and withdrew" were given the projects
# that reached operation in 2019. The year this answer reads is the year of operation, and it reads only projects that reached it
AVOID = tuple(globals().get("AVOID", ())) + ("withdr", "entered", "stay in the queue", "stayed in the queue", "still waiting", "cancel")
