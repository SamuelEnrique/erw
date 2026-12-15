"""Research answer: in how many of the last whole years the Texas evening price premium was above (or below) a level named.

Chain 910 (14 December 2026, the thirty's l02, a lender's question). The ERW's ERCOT peak premium (ercot_peak_premium_annual,
docs/methods/ercot_peak_premium.md): for each ERCOT operating year, at the bus average (HB_BUSAVG), the median real-time
price of the evening peak window less the median of the midday window, USD per MWh (peak_minus_midday_median). The
question names how many years back (two to twelve; five if it names none) or a year since, and a level in dollars per MWh
with "above", "over", "more than", "at least", "below", "under" or "less than". The years are the latest whole ones the
table holds, each with every one of its 15-minute intervals; a year in progress is not counted. The card gives each
year's premium, so the count can be read against the years themselves. A premium is a difference of two medians at the
bus average: it is not what a battery earned, and a count of years above a level is not a forecast of the next year.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "premium_years_count"
TITLE = "THE TEXAS EVENING PREMIUM: YEARS ABOVE OR BELOW A LEVEL"
ASKS = ("In how many of the last whole years was the Texas evening price premium (ERCOT's bus average, evening median less midday median) "
        "above or below a level named in dollars per MWh?")
EXAMPLE = "In how many of the last five whole years was the Texas evening premium above 10 dollars per MWh?"
# four groups, one more than premium_years, whose words this question also holds
MATCH = [("premium",), ("texas", "ercot"), ("evening", "peak"), ("how many", "number of years", "how often", "count of years")]
AVOID = ("batter", "storage", "forecast", "carbon", "hour of", "which hours", "which year", "what year")
PLACES = {"texas", "ercot", "houston"}      # session 23017 (the third twenty's k16): ERCOT's Houston hub is a hub this answer reads
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True
# the engine does not apply a condition a card has not said it reads: this card reads a level
CONDITIONS_READ = (r"at least \d[\d,]*", r"(?:greater|smaller) than")
TABLES = ["ercot_peak_premium_annual"]
HUB = "HB_BUSAVG"      # the hub read when the question names none
# chain 910 (the second twenty, m02): the hubs the table holds, and the words that name each
HUBS = {"HB_BUSAVG": ("ERCOT's bus average", (" bus average ", " hb busavg ")), "HB_HUBAVG": ("ERCOT's hub average", (" hub average ", " hb hubavg ")),
        "HB_NORTH": ("ERCOT's North hub", (" north hub ", " hb north ")), "HB_HOUSTON": ("ERCOT's Houston hub", (" houston hub ", " hb houston ")),
        "HB_SOUTH": ("ERCOT's South hub", (" south hub ", " hb south ")), "HB_WEST": ("ERCOT's West hub", (" west hub ", " hb west "))}


def _hub(question):
    """(the hub's node, whether the question named it): one hub, the bus average when none is named; a zone, a node or a region is NoData."""
    q = " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " "
    q = re.sub(r" (north|houston|south|west) (?:trading )?hub s? ?", lambda m: f" {m.group(1)} hub ", q)
    named = [node for node, (_, words) in HUBS.items() if any(w in q for w in words)]
    if len(named) > 1:
        raise NoData("the question names more than one hub; this answer reads one")
    other = re.search(r" (load zone|zone|lz \w+|node|nodal|panhandle|west texas|north texas|south texas|east texas|houston|dallas|austin|san antonio) ", q)
    if other and not named:
        raise NoData(f"the question names {other.group(1)}; the premium is held at ERCOT's four trading hubs (North, Houston, South, West), its hub "
                     "average and its bus average, not at a zone, a node or a region")
    return (named[0] if named else HUB), bool(named)
CSV_NAME = "erw_2026_research_premium_years_count.csv"
WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}
ABOVE = ("above", "over", "more than", "greater than", "at least", "exceed", "exceeded", "exceeds", "higher than")
BELOW = ("below", "under", "less than", "smaller than", "lower than", "at most")


def _hit(value, way, level):
    """above and below are strict; "at least" and "at most" take the level itself."""
    return {"above": value > level, "below": value < level, "at or above": value >= level, "at or below": value <= level}[way]


def _level(question):
    q = (question or "").lower()
    m = re.search(r"\b(" + "|".join(ABOVE + BELOW) + r")\s+(?:usd\s*|us\$\s*|\$\s*)?(\d[\d,]*(?:\.\d+)?)\s*(?:usd|dollars?|\$)?", q)
    if not m:
        raise NoData("the question names no level in dollars per MWh with above or below; this answer counts the years above or below a level")
    way = {"at least": "at or above", "at most": "at or below"}.get(m.group(1), "above" if m.group(1) in ABOVE else "below")
    return way, float(m.group(2).replace(",", ""))


def _span(question):
    """(how many years back, or None; the year since, or None)."""
    q = (question or "").lower()
    since = re.search(r"\bsince (?:the (?:start|beginning|end) of )?((?:19|20)\d\d)\b", q)
    if since:
        return None, int(since.group(1))
    m = re.search(r"\b(?:last|past|previous)\s+(\d{1,2}|" + "|".join(WORDS) + r")\s+(?:whole |full |complete |calendar )*years?\b", q)
    if m:
        k = int(m.group(1)) if m.group(1).isdigit() else WORDS[m.group(1)]
        if not 2 <= k <= 12:
            raise NoData("this answer counts over two to twelve years")
        return k, None
    if re.search(r"\b(?:last|past|previous)\s+[a-z0-9-]+\s+(?:whole |full |complete |calendar )*years\b", q):      # "the last twenty years": a span named and not read
        raise NoData("the question names a span of years this answer does not read; it counts over the last two to twelve whole years, or the years since one named")
    if re.search(r"\b(?:19|20)\d\d\b", q):
        raise NoData("the question names a year without \"since\"; this answer counts over the last whole years, or the years since one named")
    return 5, None


def compute(in_dir=None, question=None):
    way, level = _level(question)
    back, since = _span(question)
    hub, hub_named = _hub(question)
    p = read_table("ercot_peak_premium_annual", in_dir, keep=lambda c: (c["entity"] == f"ercot:{hub}") & c["variable"].isin(["peak_minus_midday_median", "n_intervals"]))
    prem = {r["ts_utc"][:4]: (float(r["value"]), r["retrieved_at"]) for _, r in p[p["variable"] == "peak_minus_midday_median"].iterrows() if r["ts_utc"][5:7] == "01"}
    n = {r["ts_utc"][:4]: int(float(r["value"])) for _, r in p[p["variable"] == "n_intervals"].iterrows() if r["ts_utc"][5:7] == "01"}
    whole = sorted(y for y in prem if n.get(y, 0) >= (366 if int(y) % 4 == 0 else 365) * 96)
    if not whole:
        raise NoData("no whole year of the premium is held")
    if since is not None:
        years = [y for y in whole if int(y) >= since]
        if not years or int(years[0]) != since:
            raise NoData(f"the premium of {since} is not held for every one of its 15-minute intervals; the first whole year held is {whole[0]}")
    else:
        years = whole[-back:]
        if len(years) < back:
            raise NoData(f"only {len(years)} whole years of the premium are held, from {whole[0]}")
    want = list(range(int(years[0]), int(years[-1]) + 1))
    if [int(y) for y in years] != want:
        raise NoData("a year between " + years[0] + " and " + years[-1] + " is not held whole: " + ", ".join(str(y) for y in want if str(y) not in years))
    rows = [{"year": int(y), "hub": hub, "premium_usd_mwh": prem[y][0], "intervals": n[y], "level_usd_mwh": level, "way": way,
             "counted": int(_hit(prem[y][0], way, level)), "table": TABLES[0], "read": prem[y][1]} for y in years]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES],
                  "asks": f"In how many of the {len(years)} whole years from {years[0]} to {years[-1]} was the Texas evening price premium at {HUBS[hub][0]} {way} USD {fmt(level, 2)} per MWh?"
                          + ("" if hub_named else " (No hub was named: the bus average.)")}


def numbers(rows):
    hi, lo = max(rows, key=lambda r: r["premium_usd_mwh"]), min(rows, key=lambda r: r["premium_usd_mwh"])
    return {"years": len(rows), "first_year": rows[0]["year"], "last_year": rows[-1]["year"], "level_usd_mwh": rows[0]["level_usd_mwh"],
            "way": rows[0]["way"], "years_counted": sum(r["counted"] for r in rows), "highest_year": hi["year"], "highest_usd_mwh": hi["premium_usd_mwh"],
            "lowest_year": lo["year"], "lowest_usd_mwh": lo["premium_usd_mwh"], "latest_usd_mwh": rows[-1]["premium_usd_mwh"]}


def card(rows, meta, n):
    which = [str(r["year"]) for r in rows if r["counted"]]
    place = HUBS[rows[0]["hub"]][0]
    sub = (f"The Texas evening premium at {place} was {n['way']} USD {fmt(n['level_usd_mwh'], 2)} per MWh in {n['years_counted']} of the {n['years']} whole years "
           f"from {n['first_year']} to {n['last_year']}" + (": " + ", ".join(which) if which else ""))
    why = ("Year by year, USD per MWh: " + "; ".join(f"{r['year']} {fmt(r['premium_usd_mwh'], 2)}" for r in rows)
           + f". The highest was {n['highest_year']} and the lowest {n['lowest_year']}. The premium is the ERW's ERCOT peak premium at {place} "
           f"({rows[0]['hub']}): the median real-time price of the evening peak window less the median of the midday window, each year's 15-minute intervals in "
           "Central time, all of them held (docs/methods/ercot_peak_premium.md). It is a difference of two medians, not what a battery earned, and a count "
           "of past years is not a forecast of the next.")
    chart = {"kind": "bars_free", "x": [str(r["year"]) for r in rows], "x_label": "ERCOT operating year",
             "series": [{"name": "Evening premium, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [r["premium_usd_mwh"] for r in rows]},
                        {"name": "The level named, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": [n["level_usd_mwh"] for _ in rows]}],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Years {n['way']} USD {fmt(n['level_usd_mwh'], 2)}", "of", f"{n['years']} years", "counted", str(n["years_counted"]), ""),
                         callout("Texas evening premium", str(n["lowest_year"]), f"USD {fmt(n['lowest_usd_mwh'], 2)}", str(n["highest_year"]),
                                 f"USD {fmt(n['highest_usd_mwh'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, premium_years_count). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("year")
level, way = float(d["level_usd_mwh"].iloc[0]), d["way"].iloc[0]
v = d["premium_usd_mwh"]
hit = {"above": v > level, "below": v < level, "at or above": v >= level, "at or below": v <= level}[way]
print("years=%%d" %% len(d))
print("years_counted=%%d" %% int(hit.sum()))
print("highest_usd_mwh=%%.4f" %% d["premium_usd_mwh"].max())
print("lowest_usd_mwh=%%.4f" %% d["premium_usd_mwh"].min())
print("latest_usd_mwh=%%.4f" %% d["premium_usd_mwh"].iloc[-1])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, premium_years_count: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring premium_usd_mwh year level_usd_mwh, replace force",
        "sort year",
        'gen byte hit = premium_usd_mwh > level_usd_mwh if way == "above"',
        'replace hit = premium_usd_mwh < level_usd_mwh if way == "below"',
        'replace hit = premium_usd_mwh >= level_usd_mwh if way == "at or above"',
        'replace hit = premium_usd_mwh <= level_usd_mwh if way == "at or below"',
        "quietly count",
        'display "years=" r(N)',
        "quietly count if hit == 1",
        'display "years_counted=" r(N)',
        "quietly summarize premium_usd_mwh",
        'display "highest_usd_mwh=" %12.4f r(max)',
        'display "lowest_usd_mwh=" %12.4f r(min)',
        'display "latest_usd_mwh=" %12.4f premium_usd_mwh[_N]',
    ])


SOURCE_PATH = os.path.abspath(__file__)
