"""Research answer: what a modeled battery earned per MW in one calendar year, from energy and from ancillary services.

Chain 910 (session 23063, the seventh thirty's ib01 and ib02). "What did a 4-hour battery in ERCOT earn per MW in 2025 from energy and
ancillary services together?" was refused: the answer by month reads only the last whole months, and the hours answer only a 2-hour
battery. Modeled, not measured: the ERW's battery revenue stack (battery_stack_monthly, docs/methods/battery_stack.md), one price-taking
battery at ERCOT's hub average (HB_HUBAVG) or CAISO's SP15 hub, energy and ancillary services co-optimized hour by hour, per MW of rated
power and local month. A year's figure is the sum of its twelve local months (<strategy>_<N>h_revenue_total_usd_per_mw, with the energy
and the ancillary parts beside it); every month must be whole (the model solved every one of its days), because a month's revenue is the
sum over its held days and is never scaled up: a year with a month short is refused by name. The grid, the duration (2 hours when none is
named, said) and the strategy (perfect foresight, the upper bound, when none is named, said) are read as the answer by month reads them
(q_battery_month_revenue.read_question). One year set against another ("from 2023 to 2025", "in 2025, against 2024") is asked once a year
(YEAR_SIDES); one grid against the other, once a grid (SIDES). Capacity payments, the battery's costs and the effect of a fleet on prices
are not in the model.
"""

import calendar
import os
import re

import engine_places as ep
import q_battery_month_revenue as bm
from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line

NAME = "battery_year_revenue"
TITLE = "WHAT A MODELED BATTERY EARNED IN A YEAR"
ASKS = ("What did a modeled 2-, 4- or 8-hour battery in ERCOT or CAISO earn per MW in one calendar year (the ERW's battery revenue model), "
        "from energy and from ancillary services, and one year or one grid against another?")
EXAMPLE = "What did a 4-hour battery in ERCOT earn per MW in 2025 from energy and ancillary services together?"
YEAR_WORDS = tuple(f" {y} " for y in range(2018, 2031))      # engine.words pads every word with spaces; the table begins in 2018
# five groups, as the answer by month has: the hours answer (battery_half_revenue_texas) holds four of these words
MATCH = [("batter",), ("ercot", "texas", "caiso", "california"), ("earn", "revenue", "income", " make ", " made "), YEAR_WORDS,
         ("hour", "per mw", " mw ", "megawatt")]
# the answer by month's words, but ancillary services are this answer's own figure; energy alone, from a model that sets energy and
# ancillary services together, is not (session 23045)
# session 23079 (the ninth thirty's kb01): "arbitrage" is no longer avoided; read_question takes "how much of it came from arbitrage" (the energy
# part of the modeled total, said as set together with ancillary services) and refuses arbitrage asked any other way, by name
AVOID = (" half ", "50%", "which hour", "what hour", " share of revenue", "concentrat", "premium", "capacity payment", "resource adequacy",
         "carbon", "co2", "forecast", "developer", "owner", "fleet", "queue", "discharg", "debt", "profit", "actual", "really", "stress", "storm",
         " uri ", "median", "percentile", "energy alone", "energy only", "energy-only", "energy market alone", "ancillary alone",
         "without ancillary", "no ancillary", "regulation alone") + HOUR_OF_DAY
PLACES = {"ercot", "texas", "caiso", "california"}
COVERS = {"revenue", "earn", "price", "4-hour", "4 hour", "four-hour", "four hour", "8-hour", "8 hour"}
TAKES_QUESTION = True
ANY_YEAR = True
YEAR_SIDES = True
SIDES = (("ercot", "texas"), ("caiso", "california"))
TABLES = ["battery_stack_monthly"]
CSV_NAME = "erw_2026_research_battery_year_revenue.csv"
YEAR = re.compile(r"(?<![0-9])((?:19|20)\d\d)(?![0-9])")
# session 23068: a count of months, or an amount the months are set against ("less than USD 5,000", "above $10,000")
THRESHOLD = re.compile(r"\b(?:in )?how many (?:of the )?months\b|\b(?:less|more|fewer|lower|higher) than (?:usd |\$ ?)?\d|"
                       r"\b(?:below|above|under|over|exceed\w*|at least|at most) (?:usd |\$ ?)?\d", re.I)


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    # the duration and the strategy are every side's (a side that differed would be another question); the hub is named on each side's own card
    return ("total_usd_per_mw", f"Modeled revenue per MW of rated power of a {meta['duration']}-hour battery {bm.STRATEGIES[meta['strategy']][0]}, "
            f"in {meta['year']}", "USD {} per MW", 0)


def read_question(question):
    """(grid, duration in hours, strategy, year, what was not named), or NoData."""
    # chain 910 (session 23068, the eighth thirty's jb02 and jd05): "in how many months of 2025 did a 2-hour battery earn less than USD 5,000
    # per MW" was given the year's sum; a count of months against an amount, and a part of a year, are refused by name
    refuse_part_of_year(question)
    low = " " + re.sub(r"[^a-z0-9%,-]+", " ", (question or "").lower()) + " "
    if "arbitrage" in low and not re.search(ep.ARBITRAGE_PART, low):
        raise NoData(ep._ARBITRAGE)
    against = THRESHOLD.search(question or "")
    if against:
        raise NoData(f"the question asks for the months against an amount ({against.group(0).strip()}); this answer gives the year's sum, its "
                     "energy and ancillary parts and its highest and lowest month, and no count of months above or below an amount (the "
                     "file holds each month's figure)")
    years = sorted(set(YEAR.findall(question or "")))
    if len(years) != 1:
        raise NoData("the question names more than one year; this answer reads one calendar year, and one year set against another is asked "
                     "once a year" if years else "the question names no year; this answer reads one calendar year")
    rest = re.sub(r"(?i)\bcalendar year\b", "year", YEAR.sub(" ", question or ""))
    grid, dur, strat, _months, unsaid = bm.read_question(rest)
    return grid, dur, strat, int(years[0]), unsaid


def compute(in_dir=None, question=None):
    grid, dur, strat, year, unsaid = read_question(question)
    entity, grid_name, hub_words = bm.GRIDS[grid]
    d = read_table("battery_stack_monthly", in_dir, usecols=["entity", "ts_utc", "value", "retrieved_at", "x_strategy", "x_duration_hours", "x_metric"],
                   keep=lambda c: (c["entity"] == entity) & (c["x_strategy"] == strat) & (c["x_duration_hours"].astype(str).str.replace(".0", "", regex=False) == str(dur))
                   & c["x_metric"].isin(bm.METRICS) & c["ts_utc"].str.startswith(str(year)))
    by = {}
    for _, r in d.iterrows():
        if r["x_metric"] in by.get(r["ts_utc"][:7], {}):
            raise NoData("the table holds more than one row for a month and a metric; it is not read")
        by.setdefault(r["ts_utc"][:7], {})[r["x_metric"]] = (float(r["value"]), r["retrieved_at"])
    want = [f"{year}-{m:02d}" for m in range(1, 13)]

    def days(mo):
        return (int(by[mo]["days_held"][0]) if "days_held" in by.get(mo, {}) else 0, calendar.monthrange(year, int(mo[5:7]))[1])

    def whole(mo):
        b = by.get(mo, {})
        return "revenue_total_usd_per_mw" in b and "days_in_month" in b and int(b["days_in_month"][0]) == days(mo)[1] and days(mo)[0] == days(mo)[1]

    short = [mo for mo in want if not whole(mo)]
    if short:
        more = f"; and {len(short) - 4} more months" if len(short) > 4 else ""
        raise NoData(f"{year} is not held whole for a modeled {dur}-hour battery at {hub_words}, {bm.STRATEGIES[strat][0]}: "
                     + "; ".join(f"{bm.label(mo)} is held for {days(mo)[0]} of its {days(mo)[1]} days" for mo in short[:4]) + more
                     + "; a year's revenue is the sum of its twelve months, and a month is never scaled up")
    rows = []
    for mo in want:
        b = by[mo]
        rows.append({"month": mo, "grid": grid_name, "hub": entity.split(":", 1)[1], "strategy": strat, "duration_hours": dur,
                     "revenue_total_usd_per_mw": b["revenue_total_usd_per_mw"][0],
                     "revenue_energy_usd_per_mw": b["revenue_energy_usd_per_mw"][0] if "revenue_energy_usd_per_mw" in b else None,
                     "revenue_ancillary_usd_per_mw": b["revenue_ancillary_usd_per_mw"][0] if "revenue_ancillary_usd_per_mw" in b else None,
                     "days_held": days(mo)[0], "days_in_month": days(mo)[1], "table": TABLES[0], "read": max(v[1] for v in b.values())})
    lines = [table_line(t, in_dir) for t in TABLES]
    for x in lines:      # the rows read rest on one grid's prices, and the revenue is the ERW's model
        x["publisher"] = f"{grid_name} (prices; the revenue is modeled by the ERW)"
    said = (" (" + "; ".join(unsaid) + ")") if unsaid else ""
    return rows, {"tables": lines, "grid": grid_name, "hub_words": hub_words, "strategy": strat, "duration": dur, "year": year, "unsaid": unsaid,
                  "arbitrage": "arbitrage" in (question or "").lower(),
                  "asks": (f"What did a modeled {dur}-hour battery at {hub_words} earn per MW of rated power in {year}, {bm.STRATEGIES[strat][0]}, "
                           f"from energy and from ancillary services?{said}")}


def numbers(rows):
    rs = sorted(rows, key=lambda r: r["month"])
    tot = sum(r["revenue_total_usd_per_mw"] for r in rs)
    hi = max(rs, key=lambda r: r["revenue_total_usd_per_mw"])      # the earliest month on a tie
    lo = min(rs, key=lambda r: r["revenue_total_usd_per_mw"])
    n = {"year": int(rs[0]["month"][:4]), "months": len(rs), "duration_hours": rs[0]["duration_hours"], "total_usd_per_mw": round(tot, 4),
         "high_month": hi["month"], "high_usd_per_mw": round(hi["revenue_total_usd_per_mw"], 4),
         "low_month": lo["month"], "low_usd_per_mw": round(lo["revenue_total_usd_per_mw"], 4)}
    if all(r["revenue_energy_usd_per_mw"] is not None and r["revenue_ancillary_usd_per_mw"] is not None for r in rs):
        en = sum(r["revenue_energy_usd_per_mw"] for r in rs)
        an = sum(r["revenue_ancillary_usd_per_mw"] for r in rs)
        n.update({"energy_usd_per_mw": round(en, 4), "ancillary_usd_per_mw": round(an, 4)})
        if tot > 0:
            n["ancillary_share_pct"] = round(an / tot * 100, 6)
    return n


def card(rows, meta, n):
    rs = sorted(rows, key=lambda r: r["month"])
    dur, strat, year = meta["duration"], meta["strategy"], meta["year"]
    # session 23079: asked what part came from arbitrage, the energy part is said for what it is, charging and discharging in a schedule set
    # together with ancillary services
    energy = (" from energy, the charging and discharging of a schedule set together with ancillary services (not what arbitrage alone would "
              "earn)," if meta.get("arbitrage") else " from energy")
    split = (f": USD {fmt(n['energy_usd_per_mw'], 0)}{energy} and USD {fmt(n['ancillary_usd_per_mw'], 0)} from ancillary services"
             + (f" ({fmt(n['ancillary_share_pct'], 1)} percent of the total)" if "ancillary_share_pct" in n else "")) if "energy_usd_per_mw" in n else ""
    sub = (f"A modeled {dur}-hour battery at {meta['hub_words']} earned USD {fmt(n['total_usd_per_mw'], 0)} per MW of rated power in {year}, "
           f"{bm.STRATEGIES[strat][0]}{split}")
    each = "; ".join(f"{bm.label(r['month'])} {fmt(r['revenue_total_usd_per_mw'], 0)}" for r in rs)
    why = (f"Modeled, not measured: the ERW's battery revenue model (battery_stack_monthly, variable {strat}_{dur}h_revenue_total_usd_per_mw and its "
           "energy and ancillary parts; docs/methods/battery_stack.md), USD per MW of rated power in each local month, energy and ancillary services "
           "set together hour by hour, so neither part is what the battery would earn from that market alone. The model's assumptions: one "
           "price-taking battery at the hub's price, hour by hour, round trip 86 percent (so charging cost and losses are in it), each local day from "
           f"empty, at most one full cycle a day, reserves paid their capacity price and never deployed. {bm.STRATEGIES[strat][1]} The year is the sum "
           f"of its twelve local months, each whole (the model solved every one of its days), USD per MW: {each}. The lowest month was "
           f"{bm.label(n['low_month'])} and the highest {bm.label(n['high_month'])}."
           + (" " + "; ".join(meta["unsaid"]).capitalize() + "." if meta["unsaid"] else "")
           + " Left out: capacity or resource adequacy payments, the battery's capital and operating costs, degradation and outages, the battery's own "
           "node (the hub's price is used), and the effect of a fleet of batteries on prices, ancillary prices most of all.")
    chart = {"kind": "bars_free", "x": [r["month"] for r in rs], "x_label": f"Month of {year}, {meta['grid']}, modeled {dur}-hour battery {bm.STRATEGIES[strat][0]}",
             "series": [{"name": "Modeled revenue, USD per MW of rated power", "type": "bar", "unit": "USD/MW",
                         "values": [round(r["revenue_total_usd_per_mw"], 0) for r in rs]}],
             "y_left_label": "USD per MW in the month", "decimals": 0}
    calls = [callout(f"Modeled revenue in a month of {year}", "lowest, " + bm.label(n["low_month"]), f"USD {fmt(n['low_usd_per_mw'], 0)}",
                     "highest, " + bm.label(n["high_month"]), f"USD {fmt(n['high_usd_per_mw'], 0)}", "per MW")]
    if "energy_usd_per_mw" in n:
        calls.append(callout("Energy and ancillary services", "energy", f"USD {fmt(n['energy_usd_per_mw'], 0)}", "ancillary services",
                             f"USD {fmt(n['ancillary_usd_per_mw'], 0)}", "per MW"))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": calls}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_year_revenue). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str}).sort_values("month").reset_index(drop=True)
v = d["revenue_total_usd_per_mw"]
hi, lo = v.idxmax(), v.idxmin()
print("year=%%d" %% int(d["month"].iloc[0][:4]))
print("months=%%d" %% len(d))
print("duration_hours=%%d" %% d["duration_hours"].iloc[0])
print("total_usd_per_mw=%%.4f" %% v.sum())
print("high_month=%%s" %% d["month"][hi])
print("high_usd_per_mw=%%.4f" %% v[hi])
print("low_month=%%s" %% d["month"][lo])
print("low_usd_per_mw=%%.4f" %% v[lo])
if d["revenue_energy_usd_per_mw"].notna().all() and d["revenue_ancillary_usd_per_mw"].notna().all():
    print("energy_usd_per_mw=%%.4f" %% d["revenue_energy_usd_per_mw"].sum())
    print("ancillary_usd_per_mw=%%.4f" %% d["revenue_ancillary_usd_per_mw"].sum())
    if v.sum() > 0:
        print("ancillary_share_pct=%%.6f" %% (d["revenue_ancillary_usd_per_mw"].sum() / v.sum() * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_year_revenue: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring revenue_total_usd_per_mw revenue_energy_usd_per_mw revenue_ancillary_usd_per_mw days_held days_in_month duration_hours, replace force",
        "sort month",
        'display "year=" substr(month[1], 1, 4)',
        'display "months=" _N',
        'display "duration_hours=" duration_hours[1]',
        "quietly summarize revenue_total_usd_per_mw",
        "local total = r(sum)",
        'display "total_usd_per_mw=" %14.4f `total\'',
        'display "high_usd_per_mw=" %14.4f r(max)',
        'display "low_usd_per_mw=" %14.4f r(min)',
        "quietly summarize revenue_energy_usd_per_mw",
        'display "energy_usd_per_mw=" %14.4f r(sum)',
        "quietly summarize revenue_ancillary_usd_per_mw",
        'display "ancillary_usd_per_mw=" %14.4f r(sum)',
        'display "ancillary_share_pct=" %12.6f r(sum) / `total\' * 100',
        "sort revenue_total_usd_per_mw month",
        'display "low_month=" month[1]',
        "gsort -revenue_total_usd_per_mw month",
        'display "high_month=" month[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)
