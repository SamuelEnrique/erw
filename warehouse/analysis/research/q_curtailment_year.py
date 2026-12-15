"""Research answer: how much wind and solar a grid curtailed in a year, in MWh, against the year before.

Chain 840 (part D2, the sixty's c06, refused until now). The ERW's monthly curtailment table (iso_curtailment_monthly,
derived from the operators' own daily records by the curtailment method, docs/methods/curtailment.md): CAISO's and the
Southwest Power Pool's curtailed solar and wind, MWh, each month. A month is in that table only when every one of its days
is held, so a year is answered only when all twelve of its months are there. The question names the grid (CAISO or SPP), a
year (else the latest whole year held) and may name one fuel (wind or solar; else both). ERCOT's curtailment is held as a
daily estimate against the resources' limits, not in this table, and is not read here.
"""

import os
import re

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line, pct_of
from research_common import month_span      # session 23095

NAME = "curtailment_year"
TITLE = "WIND AND SOLAR CURTAILED IN A YEAR"
ASKS = "How much wind and solar did CAISO or the Southwest Power Pool curtail in a year, in MWh, against the year before?"
# chain 910 (session 23035, the fifth thirty's ga04): "in which month of 2025 did CAISO curtail the most wind and solar, and in which the
# least" holds none of the third group's words and was refused against the answer of another question; the months are this answer's own rows
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool"), ("how much", "mwh", "gwh", "twh", "total", "in 20", "which month", "what month")]
# chain 910 (session 23059, the seventh thirty's id03): "Is curtailment in California getting worse year over year?" was picked by no
# answer. A grid's year against the year before is this answer's own figure (with no year named, the latest whole year)
MATCH[2] = MATCH[2] + ("year over year", "year-over-year", "worse", "than the year before", "than a year before", "than last year")
# chain 840 (BW33): an hour of the day is not the period's figure. Chain 910 (session 23035, found by the builder of the curtailment hours'
# price): "what would a battery have paid to charge only in the hours CAISO curtailed solar" was given the year's MWh: a bill is not the MWh
AVOID = ("rise fastest", "fastest", "price", "forecast", "hour of", "which hour", "share", "percent", "batter", " paid", " pay ", " cost", "dollar") + HOUR_OF_DAY
# session 23055 (the seventh thirty's ia03): "on how many days of 2025 did CAISO curtail more than 10,000 MWh" was given the year's MWh;
# a count of days, or one day, is the days answer's (q_curtailment_days)
AVOID = AVOID + ("how many days", "number of days", "count of days", "which day", "what day", "on how many", "days did", "days was", "days were",
                 "days saw", "days had", "days with", "days when", "days on which")
# session 23068 (the eighth thirty's ja07): "how clean was the grid in those hours" asks for the CO2 rate in the curtailment hours, the
# curtailment-hours answer's figure, and was given the year's curtailment
AVOID = AVOID + (" how clean ", " how dirty ", " cleaner than ", " dirtier than ", " cleanest ", " dirtiest ", "in those hours", "in the hours")
# chain 910 (session 23075, the ninth thirty's ka07): the largest single day is the daily answer's (q_curtailment_days), not a year's
AVOID = AVOID + ("single day", "largest day", "biggest day", "worst day", "record day", "highest day", "heaviest day", "peak day",
                 "most in a day", "most in one day", "day with the most", "day of the most")
# session 23078 (the ninth thirty's ka08): the year of a span with the most, or each year of a span, is the years answer's (q_curtailment_years)
AVOID = AVOID + ("which year", "what year", "which of the years", "year with the most", "year with the least", "year of the most", "worst year",
                 "record year", "peak year", "biggest year", "largest year", "highest year", "lowest year", "each year", "every year",
                 "year by year", "each of the years", "each whole year")
PLACES = {"caiso", "california", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True      # chain 840 (the sixth twenty's g06): a month named, against the same month a year before
TABLES = ["iso_curtailment_monthly"]
GRIDS = {"caiso:ISO": ("CAISO", (" caiso ", " california ")), "spp:SPP": ("the Southwest Power Pool", (" spp ", " southwest power pool "))}
CSV_NAME = "erw_2026_research_curtailment_year.csv"


def read_question(question):
    # chain 910 (session 23068, the eighth thirty's jd05): "the first quarter of 2025, against the first quarter of 2024" was given the
    # two whole years; a part of a year is refused by name (a month named with its year is read)
    refuse_part_of_year(question, "a whole calendar year, or one month named with its year")
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    grids = [e for e, (_, words) in GRIDS.items() if any(w in q for w in words)]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (CAISO or the Southwest Power Pool), or more than one")
    fuels = [f for f in ("solar", "wind") if f" {f} " in q]
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if month_span(question):      # session 23095: a span of months names its own years ("December 2024 to February 2025"); compute reads it
        years = []
    if len(years) == 2 and int(years[1]) - int(years[0]) == 1 and re.search(rf"\b(?:against|compared with|versus|vs) {years[0]}\b", q):
        years = years[1:]      # chain 840 (window 2's row BW71): "in 2025 ... against 2024", its own line, is the later year
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one, against the year before")
    if " this year " in q:
        raise NoData("this year is not over; this answer reads a whole year")
    return grids[0], (fuels if len(fuels) == 1 else ["solar", "wind"]), (years[0] if years else None)


MONTH_NAMES = ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december")


def month_of(question):
    """A month named with its year ("April 2025"), as YYYY-MM, or None."""
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    found = {f"{y}-{MONTH_NAMES.index(m) + 1:02d}" for m, y in re.findall(r"\b(" + "|".join(MONTH_NAMES) + r") ((?:19|20)\d\d)\b", q)}
    if len(found) > 1:
        raise NoData("the question names more than one month; this answer reads one")
    return found.pop() if found else None


def compute(in_dir=None, question=None):
    ent, fuels, year = read_question(question)
    vars_ = [f"curtailed_{f}_mwh" for f in fuels]
    d = read_table("iso_curtailment_monthly", in_dir, keep=lambda c: (c["entity"] == ent) & c["variable"].isin(vars_))
    if d.empty:
        raise NoData(f"no curtailment of {GRIDS[ent][0]} is held")
    d["month"] = d["ts_utc"].str[:7]
    span = month_span(question)
    if span:
        # chain 910 (session 23095, the eleventh thirty's ma03): "over March through May 2025" was given May alone. The months of the span
        # summed, every one held for every fuel asked, against the same months a year before (when every one of those is held)
        first, last, months, words = span
        what = " and ".join(fuels)
        prior = [f"{int(m[:4]) - 1}{m[4:]}" for m in months]
        t = lambda m: f"{MONTH_NAMES[int(m[5:]) - 1].title()}"      # noqa: E731
        before = (f"{t(prior[0])} to {t(prior[-1])} {prior[-1][:4]}" if prior[0][:4] == prior[-1][:4]
                  else f"{t(prior[0])} {prior[0][:4]} to {t(prior[-1])} {prior[-1][:4]}")
        rows = []
        for ms, role in ((months, "year"), (prior, "year_before")):
            g = d[d["month"].isin(ms)].sort_values(["month", "variable"])
            whole = all(((g["month"] == m) & (g["variable"] == v)).any() for m in ms for v in vars_)
            if role == "year" and not whole:
                miss = [m for m in ms if not all(((g["month"] == m) & (g["variable"] == v)).any() for v in vars_)]
                raise NoData(f"{GRIDS[ent][0]}'s curtailment of {what} is not held for every month of {words} (not held: {', '.join(miss)}; a month is "
                             "held only when every one of its days is)")
            if not whole:
                continue
            rows += [{"role": role, "grid": GRIDS[ent][0], "month": r["month"], "fuel": r["variable"].split("_")[1], "mwh": float(r["value"]),
                      "table": TABLES[0], "read": r["retrieved_at"]} for _, r in g.iterrows()]
        return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "name": GRIDS[ent][0], "year": words, "before": before,
                      "kind": "the months named", "what": what, "span": months,
                      "asks": f"How much {what} did {GRIDS[ent][0]} curtail over {words}, in MWh, against {before}?"}
    mon = month_of(question)
    if mon:      # chain 840 (the sixth twenty's g06): one month, against the same month a year before
        prior = f"{int(mon[:4]) - 1}{mon[4:]}"
        what = " and ".join(fuels)
        label = lambda m: f"{MONTH_NAMES[int(m[5:]) - 1].title()} {m[:4]}"      # noqa: E731
        rows = []
        for m, role in ((mon, "year"), (prior, "year_before")):
            g = d[d["month"] == m].sort_values("variable")
            if m == mon and set(g["variable"]) != set(vars_):
                raise NoData(f"{GRIDS[ent][0]}'s curtailment of {what} is not held for {label(mon)} (a month is held only when every one of its days is)")
            if m == prior and set(g["variable"]) != set(vars_):
                continue
            rows += [{"role": role, "grid": GRIDS[ent][0], "month": r["month"], "fuel": r["variable"].split("_")[1], "mwh": float(r["value"]),
                      "table": TABLES[0], "read": r["retrieved_at"]} for _, r in g.iterrows()]
        return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "name": GRIDS[ent][0], "year": label(mon), "before": label(prior),
                      "kind": "the month named", "what": what, "month": mon,
                      "asks": f"How much {what} did {GRIDS[ent][0]} curtail in {label(mon)}, in MWh, against {label(prior)}?"}
    whole = sorted(y for y in set(d["month"].str[:4]) if all(((d["month"] == f"{y}-{k:02d}") & (d["variable"] == v)).any()
                                                            for k in range(1, 13) for v in vars_))
    if year is None:
        if not whole:
            raise NoData(f"no whole year of {GRIDS[ent][0]}'s curtailment is held")
        year, kind = whole[-1], "no year was named: the latest whole year held"
    elif year not in whole:
        miss = [f"{year}-{k:02d}" for k in range(1, 13) if not (d["month"] == f"{year}-{k:02d}").any()]
        raise NoData(f"{GRIDS[ent][0]}'s curtailment is not held for every month of {year}" + (f" (not held: {', '.join(miss[:6])})" if miss else ""))
    else:
        kind = "the year named"
    before = str(int(year) - 1)
    rows = []
    for y, role in ((year, "year"), (before, "year_before")):
        if y != year and y not in whole:
            continue
        g = d[d["month"].str[:4] == y].sort_values(["month", "variable"])
        rows += [{"role": role, "grid": GRIDS[ent][0], "month": r["month"], "fuel": r["variable"].split("_")[1], "mwh": float(r["value"]),
                  "table": TABLES[0], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    what = " and ".join(fuels)
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "name": GRIDS[ent][0], "year": year, "before": before, "kind": kind,
                  "what": what,
                  # chain 910 (session 23019, the second thirty's d06): "in each month of 2025" was given the year's total
                  # session 23035 (ga04): "in which month ... the most, and in which the least" asks the same range of the twelve
                  "each": bool(re.search(r"\b(?:each|every|which|what) months?\b|\bmonth by month\b|\bby month\b|\bmonthly\b", (question or "").lower())),
                  "asks": f"How much {what} did {GRIDS[ent][0]} curtail in {year}, in MWh, against {before}? ({kind})"}


def numbers(rows):
    a = [r for r in rows if r["role"] == "year"]
    b = [r for r in rows if r["role"] == "year_before"]
    out = {"mwh": round(sum(r["mwh"] for r in a), 6), "months": len({r["month"] for r in a}),
           "mwh_year_before": round(sum(r["mwh"] for r in b), 6) if b else None}
    for f in ("solar", "wind"):
        v = [r["mwh"] for r in a if r["fuel"] == f]
        if v:
            out[f"{f}_mwh"] = round(sum(v), 6)
    out["change_pct"] = round((out["mwh"] - out["mwh_year_before"]) / out["mwh_year_before"] * 100, 6) if b and out["mwh_year_before"] else None
    by = {}
    for r in a:
        by[r["month"]] = by.get(r["month"], 0.0) + r["mwh"]
    top = max(by, key=by.get)
    out["top_month"], out["top_month_mwh"] = top, round(by[top], 6)
    low = min(by, key=by.get)      # session 23019: the smallest month, for a question that asks each month
    out["low_month"], out["low_month_mwh"] = low, round(by[low], 6)
    return out


def card(rows, meta, n):
    split = (f" (solar {fmt(n['solar_mwh'] / 1000, 0)} GWh, wind {fmt(n['wind_mwh'] / 1000, 0)} GWh)" if "solar_mwh" in n and "wind_mwh" in n else "")
    sub = (f"{'Over' if meta.get('span') else 'In'} {meta['year']}, {meta['name']} curtailed {fmt(n['mwh'], 0)} MWh of {meta['what']}{split}"
           + (f", {'up' if n['change_pct'] > 0 else 'down'} {fmt(abs(pct_of(n['mwh'], n['mwh_year_before'])), 1)}% from {fmt(n['mwh_year_before'], 0)} MWh in {meta['before']}"
              if n["change_pct"] is not None else f" ({meta['before']} is not held whole)")
           + ("" if meta.get("month") else f"; the most in a month was {fmt(n['top_month_mwh'], 0)} MWh, in {n['top_month']}"))
    why = (f"The ERW's monthly curtailment table, built from {meta['name']}'s own daily records by the curtailment method: "
           + (f"the month of {meta['year']} and the same month a year before. " if meta.get("month") else
              f"the {len(meta['span'])} months of {meta['year']} summed, against the same months a year before. " if meta.get("span") else      # session 23095
              f"the twelve months of {meta['year']} summed ({meta['kind']}). ")
           + "A month is in that table only when every one of its days is held, so nothing is scaled up or filled.")
    by = {}
    for r in rows:
        if r["role"] == "year":
            by[r["month"]] = by.get(r["month"], 0.0) + r["mwh"]
    ms = sorted(by)
    if meta.get("each") and not meta.get("month"):      # session 23019 (d06): the range of the twelve first, then the twelve
        sub = (f"In each month of {meta['year']}, {meta['name']} curtailed {meta['what']}: from {fmt(n['low_month_mwh'], 0)} MWh in {n['low_month']} to "
               f"{fmt(n['top_month_mwh'], 0)} MWh in {n['top_month']}, {fmt(n['mwh'], 0)} MWh over the year")
        why += " By month, MWh: " + "; ".join(f"{m} {fmt(by[m], 0)}" for m in ms) + "."
    chart = {"kind": "bars_free", "x": ms, "x_label": f"Month of {meta['year']}, {meta['name']}",
             "series": [{"name": f"Curtailed {meta['what']}, MWh", "type": "bar", "unit": "MWh", "values": [round(by[m], 0) for m in ms]}],
             "y_left_label": "MWh", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['name']}, curtailed", meta["before"], f"{fmt(n['mwh_year_before'], 0)} MWh" if n["mwh_year_before"] is not None else "not held",
                                 meta["year"], f"{fmt(n['mwh'], 0)} MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
a = d[d["role"] == "year"]
b = d[d["role"] == "year_before"]
print("mwh=%%.3f" %% a["mwh"].sum())
print("months=%%d" %% a["month"].nunique())
if len(b):
    print("mwh_year_before=%%.3f" %% b["mwh"].sum())
m = a.groupby("month")["mwh"].sum()
print("top_month_mwh=%%.3f" %% m.max())
print("low_month_mwh=%%.3f" %% m.min())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mwh, replace force",
        'summarize mwh if role == "year"',
        'display "mwh=" %16.3f r(sum)',
        'summarize mwh if role == "year_before"',
        'display "mwh_year_before=" %16.3f r(sum)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How much wind and solar did CAISO curtail in 2025, in MWh, against the year before?'


# chain 910 (session 23014): side by side (engine.side_by_side). The two grids are this answer's interchangeable entities,
# each by either of its names; the one number the grids are compared on is the MWh curtailed in the year or month read
# (of the fuel named, or of wind and solar together)
SIDES = (("spp", "southwest power pool"), ("caiso", "california"))
# chain 910 (session 23059, the seventh thirty's ia07, "How much wind did the Southwest Power Pool curtail in 2024, against 2025?", refused
# as more than one year): this answer reads one year at a time, so one year set against another is asked once a year (engine.sides_named)
YEAR_SIDES = True


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    return ("mwh", f"{meta['what'][0].upper() + meta['what'][1:]} curtailed in {meta['year']}", "MWh", 0)
