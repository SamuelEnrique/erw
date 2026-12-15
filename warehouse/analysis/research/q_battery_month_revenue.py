"""Research answer: what a modeled battery earned per MW in each of the last twelve whole months, and how far the lowest month was below the highest.

Chain 910 (session 23011, the thirty's l01). Modeled, not measured: the ERW's battery revenue stack (battery_stack_monthly,
docs/methods/battery_stack.md), one price-taking battery at ERCOT's hub average (HB_HUBAVG) or CAISO's SP15 hub, energy and
ancillary services co-optimized hour by hour, per MW of rated power and local month (variable
<strategy>_<N>h_revenue_total_usd_per_mw, USD per MW). The question names the grid (ERCOT or CAISO, one), the duration (2, 4
or 8 hours; 2 when none is named, said) and the strategy (perfect foresight, the upper bound, or the day-ahead schedule;
perfect foresight when none is named, said). The months are the twelve whole calendar months ending with the latest whole
month held (or the number of months the question names): a month is whole when the model solved every one of its days
(days_held equal to days_in_month), because a month's revenue is the sum over its held days and is never scaled up. A month
that is not whole is not counted and not filled; the card names it. Capacity payments, the battery's costs and the effect of
a fleet on prices are not in the model.
"""

import calendar
import os
import re

import pandas as pd

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, table_line

NAME = "battery_month_revenue"
TITLE = "WHAT A MODELED BATTERY EARNED, MONTH BY MONTH"
ASKS = ("What did a modeled 2-, 4- or 8-hour battery in ERCOT or CAISO earn per MW in each of the last twelve whole months (the ERW's battery "
        "revenue model), and how far was the lowest month below the highest?")
EXAMPLE = "What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?"
# five groups: the hours answer (battery_half_revenue_texas) holds four of these words, and "what it earned by month" is not "which hours earn half"
MATCH = [("batter",), ("ercot", "texas", "caiso", "california"), ("earn", "revenue", "income", " make ", " made "), ("month",),
         ("each", "every", "by month", "monthly", "per month", "a month", " last ", " past ", "trailing", "lowest", "highest")]
AVOID = (" half ", "50%", "which hour", "what hour", " share ", "concentrat", "premium", "ancillary", "regulation", "reserve", "arbitrage",
         "energy only", "energy-only", "capacity payment", "resource adequacy", "carbon", "co2", "forecast", "developer", "owner", "fleet", "queue",
         "discharg", "debt", "profit", "actual", "really", "stress", "storm", " uri ", "median", "percentile") + HOUR_OF_DAY
PLACES = {"ercot", "texas", "caiso", "california"}
COVERS = {"revenue", "earn", "price", "4-hour", "4 hour", "four-hour", "four hour", "8-hour", "8 hour"}
TAKES_QUESTION = True
TABLES = ["battery_stack_monthly"]
# the two public grids the model is built for; a row of any other entity is never read
GRIDS = {"ercot": ("ercot:HB_HUBAVG", "ERCOT", "ERCOT's hub average (HB_HUBAVG)"),
         "caiso": ("caiso:TH_SP15_GEN-APND", "CAISO", "CAISO's SP15 hub (TH_SP15_GEN-APND)")}
STRATEGIES = {"foresight": ("with perfect foresight", "Perfect foresight: energy at the hourly mean of the real-time price and ancillary services at "
                            "day-ahead prices, all known in advance. No operator knows them, so these figures are an upper bound."),
              "dayahead": ("on the day-ahead schedule", "The day-ahead schedule: energy and ancillary services at day-ahead prices, no real-time "
                           "trading; it assumes every offer clears at the day-ahead price.")}
METRICS = ["revenue_total_usd_per_mw", "revenue_energy_usd_per_mw", "revenue_ancillary_usd_per_mw", "days_held", "days_in_month"]
COUNT = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
         "eighteen": 18, "twenty four": 24, "thirty six": 36}
CSV_NAME = "erw_2026_research_battery_month_revenue.csv"


def _n(word):
    return int(word) if word.isdigit() else COUNT[word]


# chain 910 (session 23019, the second thirty's n01): "in how many of the last twelve months did it earn less than 3,000 dollars per MW"
# was given the lowest and the highest month. A level in dollars with above or below is counted; the number must be followed by its
# currency, so that "over the last 12 months" and "more than 2 hours" are not levels
LEVEL = re.compile(r"\b(less than|below|under|fewer than|smaller than|more than|above|over|greater than|at least|at most|at or above|at or below)\s+"
                   r"(?:(?:usd\s*|us\$\s*|\$\s*)(\d[\d,]*(?:\.\d+)?)|(\d[\d,]*(?:\.\d+)?)\s*(?:usd|dollars?|\$))")


def _level(question):
    """(way, level in USD per MW) when the question sets the months against a level in dollars, else None. above and below are strict."""
    m = LEVEL.search((question or "").lower())
    if not m:
        return None
    w = m.group(1)
    way = ("at or above" if w in ("at least", "at or above") else "at or below" if w in ("at most", "at or below")
           else "below" if w in ("less than", "below", "under", "fewer than", "smaller than") else "above")
    return way, float((m.group(2) or m.group(3)).replace(",", ""))


def read_question(question):
    """(grid, duration in hours, strategy, months, what was not named): read from the question's words, or NoData."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    grids = [g for g, ws in (("ercot", (" ercot ", " texas ")), ("caiso", (" caiso ", " california "))) if any(w in q for w in ws)]
    if len(grids) != 1:
        raise NoData("the question names more than one grid; this answer reads one, ERCOT or CAISO" if grids else
                     "the question names no grid; the battery revenue model is held for ERCOT and CAISO")
    # chain 910 (the twenty near neighbours, n10): the model is run at one place a grid, ERCOT's hub average and CAISO's SP15 hub;
    # a question that names another hub, a zone or a node was given the hub average's figure as if it were that place's
    other = re.search(r"\b(west hub|north hub|south hub|houston hub|panhandle|hb west|hb north|hb south|hb houston|np15|zp26|load zone|lz \w+|node|nodal|"
                      r"west texas|north texas|south texas|houston|dallas|austin|san antonio)\b", q)
    if other:
        raise NoData(f"the question names {other.group(1)}; the battery revenue model is held at ERCOT's hub average (HB_HUBAVG) and at CAISO's SP15 hub only, "
                     "not at another hub, a zone or a node")
    if re.search(r"\b(kw|kilowatt|kilowatts|kwh|mwh|kw month|kw year)\b", q):
        raise NoData("the model's revenue is held in USD per MW of rated power in a month; it is not given here per kW, per kWh or per MWh")
    if re.search(r"\b(this month|this year|year to date|so far|last year|calendar year)\b", q):
        raise NoData("this answer reads whole months in a row ending with the latest whole month held (twelve unless a number of months is named); "
                     "a month in progress, a year to date or a calendar year is not what it gives")
    words = "|".join(sorted(COUNT, key=len, reverse=True))
    durs = sorted({_n(m) for m in re.findall(rf"\b(\d+|{words}) ?(?:hours?|hrs?|h)\b", q)})
    if len(durs) > 1:
        raise NoData("the question names more than one duration; this answer reads one battery, of 2, 4 or 8 hours")
    if durs and durs[0] not in (2, 4, 8):
        raise NoData(f"a {durs[0]}-hour battery is not modeled; the table holds 2, 4 and 8 hours")
    fore = "foresight" in q or " perfect " in q
    da = " day ahead " in q or "dayahead" in q or " dam " in q or " schedule" in q
    if fore and da:
        raise NoData("the question names more than one strategy; this answer reads one, perfect foresight or the day-ahead schedule")
    if re.search(r"\b(?:last|past|previous|latest) month\b", q):
        raise NoData("one month alone is not what this answer gives; it reads the twelve whole months ending with the latest whole month held, "
                     "or the number of months named")
    m = re.search(rf"\b(?:last|past|previous|trailing|latest|recent) (\d+|{words}) (?:whole |full |calendar |complete )*months\b", q)
    loose = re.search(r"\b(?:last|past|previous|trailing|latest|recent) (\w+) (?:whole |full |calendar |complete )*months\b", q)
    if loose and not m:      # "the last twenty months", "the last few months": a count this answer cannot read is not taken as twelve
        raise NoData(f'"the last {loose.group(1)} months" is not a count of months this answer reads; it reads a number from 2 to 36')
    months = _n(m.group(1)) if m else 12
    if not 2 <= months <= 36:
        raise NoData(f"{months} months is outside what this answer reads: 2 to 36 whole months in a row")
    unsaid = ([] if durs else ["no duration was named: 2 hours"]) + ([] if fore or da else ["no strategy was named: perfect foresight, the upper bound"])
    return grids[0], durs[0] if durs else 2, "dayahead" if da else "foresight", months, unsaid


def label(month):
    return pd.Period(month, "M").strftime("%B %Y")


def compute(in_dir=None, question=None):
    grid, dur, strat, months, unsaid = read_question(question)
    entity, grid_name, hub_words = GRIDS[grid]
    d = read_table("battery_stack_monthly", in_dir, usecols=["entity", "ts_utc", "value", "retrieved_at", "x_strategy", "x_duration_hours", "x_metric"],
                   keep=lambda c: (c["entity"] == entity) & (c["x_strategy"] == strat) & (c["x_duration_hours"].astype(str).str.replace(".0", "", regex=False) == str(dur))
                   & c["x_metric"].isin(METRICS))
    if d.empty:
        raise NoData(f"no rows of the battery revenue model for {grid_name}, {dur} hours, {strat}")
    if d.duplicated(["ts_utc", "x_metric"]).any():
        raise NoData("the table holds more than one row for a month and a metric; it is not read")
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["ts_utc"][:7], {})[r["x_metric"]] = (float(r["value"]), r["retrieved_at"])

    def days(mo):
        return (int(by[mo]["days_held"][0]) if "days_held" in by.get(mo, {}) else 0, calendar.monthrange(int(mo[:4]), int(mo[5:7]))[1])

    def whole(mo):
        b = by.get(mo, {})
        return ("revenue_total_usd_per_mw" in b and "days_in_month" in b and int(b["days_in_month"][0]) == days(mo)[1] and days(mo)[0] == days(mo)[1])

    ready = sorted(mo for mo in by if whole(mo))
    if not ready:
        raise NoData(f"the table holds no whole month for {grid_name}, {dur} hours, {strat}")
    last = pd.Period(ready[-1], "M")
    want = [str(last - i) for i in range(months - 1, -1, -1)]
    short = [mo for mo in want if not whole(mo)]
    if short:
        raise NoData(f"the {months} months ending with {label(ready[-1])}, the latest whole month held, are not all whole: "
                     + "; ".join(f"{label(mo)} is held for {days(mo)[0]} of its {days(mo)[1]} days" for mo in short[:6])
                     + "; a month's revenue is the sum over its held days and is not scaled up")
    after = [f"{label(mo)} is held for {days(mo)[0]} of its {days(mo)[1]} days" for mo in sorted(by) if mo > ready[-1]]
    level = _level(question)
    rows = []
    for mo in want:
        b = by[mo]
        rows.append({"month": mo, "grid": grid_name, "hub": entity.split(":", 1)[1], "strategy": strat, "duration_hours": dur,
                     "revenue_total_usd_per_mw": b["revenue_total_usd_per_mw"][0],
                     "revenue_energy_usd_per_mw": b["revenue_energy_usd_per_mw"][0] if "revenue_energy_usd_per_mw" in b else None,
                     "revenue_ancillary_usd_per_mw": b["revenue_ancillary_usd_per_mw"][0] if "revenue_ancillary_usd_per_mw" in b else None,
                     "days_held": days(mo)[0], "days_in_month": days(mo)[1], "table": TABLES[0], "read": max(v[1] for v in b.values())})
    if level:      # the level and its direction are in every row, so the card's Python file counts from the CSV alone
        for r in rows:
            r["way"], r["level_usd_per_mw"] = level
    said = (" (" + "; ".join(unsaid) + ")") if unsaid else ""
    lines = [table_line(t, in_dir) for t in TABLES]
    for x in lines:      # the register names both grids' operators for this table; the rows read rest on one grid's prices, and the revenue is the ERW's model
        x["publisher"] = f"{grid_name} (prices; the revenue is modeled by the ERW)"
    return rows, {"tables": lines, "grid": grid_name, "hub_words": hub_words, "strategy": strat, "duration": dur,
                  "unsaid": unsaid, "after": after,
                  # chain 910 (session 23023, the third thirty's y01): asked in total, the sum of the months leads the card
                  "total": bool(re.search(r"\b(in total|in all|altogether|total|sum|summed|added up|cumulative)\b", (question or "").lower())),
                  "asks": (f"In how many of the {months} whole months from {label(want[0])} to {label(want[-1])} did a modeled {dur}-hour battery at "
                           f"{hub_words} earn {level[0]} USD {fmt(level[1], 0)} per MW of rated power, {STRATEGIES[strat][0]}?{said}" if level else
                           f"What did a modeled {dur}-hour battery at {hub_words} earn per MW of rated power, {STRATEGIES[strat][0]}, in each of the "
                           f"{months} whole months from {label(want[0])} to {label(want[-1])}, and how far was the lowest month below the highest?{said}")}


def numbers(rows):
    rs = sorted(rows, key=lambda r: r["month"])
    hi = max(rs, key=lambda r: r["revenue_total_usd_per_mw"])      # the earliest month on a tie
    lo = min(rs, key=lambda r: r["revenue_total_usd_per_mw"])
    total = sum(r["revenue_total_usd_per_mw"] for r in rs)
    gap = hi["revenue_total_usd_per_mw"] - lo["revenue_total_usd_per_mw"]
    n = {"months": len(rs), "first_month": rs[0]["month"], "last_month": rs[-1]["month"], "duration_hours": rs[0]["duration_hours"],
         "high_month": hi["month"], "high_usd_per_mw": round(hi["revenue_total_usd_per_mw"], 4),
         "low_month": lo["month"], "low_usd_per_mw": round(lo["revenue_total_usd_per_mw"], 4), "gap_usd_per_mw": round(gap, 4),
         "low_below_high_pct": round(gap / hi["revenue_total_usd_per_mw"] * 100, 6) if hi["revenue_total_usd_per_mw"] > 0 else None,
         "sum_usd_per_mw": round(total, 4), "mean_usd_per_mw": round(total / len(rs), 4)}
    if rs[0].get("level_usd_per_mw") is not None:      # session 23019: the months against a level named
        lv, way = float(rs[0]["level_usd_per_mw"]), rs[0]["way"]
        hit = {"above": lambda x: x > lv, "below": lambda x: x < lv, "at or above": lambda x: x >= lv, "at or below": lambda x: x <= lv}[way]
        n["level_usd_per_mw"], n["months_counted"] = lv, sum(1 for r in rs if hit(r["revenue_total_usd_per_mw"]))
    for r in rs:      # each month's own figure, as the card's paragraph and chart print it
        n["usd_per_mw_" + r["month"]] = round(r["revenue_total_usd_per_mw"], 4)
    return n


def card(rows, meta, n):
    rs = sorted(rows, key=lambda r: r["month"])
    dur, strat = meta["duration"], meta["strategy"]
    sub = (f"A modeled {dur}-hour battery at {meta['hub_words']} earned between USD {fmt(n['low_usd_per_mw'], 0)} per MW ({label(n['low_month'])}) and "
           f"USD {fmt(n['high_usd_per_mw'], 0)} per MW ({label(n['high_month'])}) a month from {label(n['first_month'])} to {label(n['last_month'])}, "
           f"{STRATEGIES[strat][0]}: the lowest month was USD {fmt(n['gap_usd_per_mw'], 0)} per MW below the highest")
    if meta.get("total") and "months_counted" not in n:      # session 23023 (y01): the sum asked for, then the range
        sub = (f"A modeled {dur}-hour battery at {meta['hub_words']} earned USD {fmt(n['sum_usd_per_mw'], 0)} per MW in total over the "
               f"{n['months']} months from {label(n['first_month'])} to {label(n['last_month'])}, {STRATEGIES[strat][0]}; the lowest month was USD "
               f"{fmt(n['low_usd_per_mw'], 0)} per MW ({label(n['low_month'])}) and the highest USD {fmt(n['high_usd_per_mw'], 0)} "
               f"({label(n['high_month'])})")
    if "months_counted" in n:      # session 23019: the count first, with the months it counts when they are few
        lv, way = n["level_usd_per_mw"], rs[0]["way"]
        hit = {"above": lambda x: x > lv, "below": lambda x: x < lv, "at or above": lambda x: x >= lv, "at or below": lambda x: x <= lv}[way]
        which = [r for r in rs if hit(r["revenue_total_usd_per_mw"])]
        named = (": " + ", ".join(f"{label(r['month'])} (USD {fmt(n['usd_per_mw_' + r['month']], 0)})" for r in which)) if 0 < len(which) <= 6 else ""
        sub = (f"A modeled {dur}-hour battery at {meta['hub_words']} earned {way} USD {fmt(lv, 0)} per MW in {n['months_counted']} of the "
               f"{n['months']} months from {label(n['first_month'])} to {label(n['last_month'])}, {STRATEGIES[strat][0]}{named}; the lowest month was USD "
               f"{fmt(n['low_usd_per_mw'], 0)} per MW and the highest USD {fmt(n['high_usd_per_mw'], 0)}")
    each = "; ".join(f"{label(r['month'])} {fmt(n['usd_per_mw_' + r['month']], 0)}" for r in rs)
    pct = f" (a gap of {fmt(n['low_below_high_pct'], 1)} percent of the highest month)" if n["low_below_high_pct"] is not None else ""
    why = (f"Modeled, not measured: the ERW's battery revenue model (battery_stack_monthly, variable {strat}_{dur}h_revenue_total_usd_per_mw; "
           f"docs/methods/battery_stack.md), USD per MW of rated power in each local month, energy and ancillary services together. The model's "
           "assumptions: one price-taking battery at the hub's price, hour by hour, round trip 86 percent (so charging cost and losses are in it), each "
           "local day from empty, at most one full cycle a day, reserves paid their capacity price and never deployed. "
           f"{STRATEGIES[strat][1]} The {n['months']} whole months ending with the latest whole month held, USD per MW: {each}. The lowest month was "
           f"USD {fmt(n['gap_usd_per_mw'], 0)} per MW below the highest{pct}; the {n['months']} months sum to USD {fmt(n['sum_usd_per_mw'], 0)} per MW. "
           "A month is whole when the model solved every one of its days; a month's revenue is the sum over its held days and is never scaled up."
           + (" Not counted, not filled: " + "; ".join(meta["after"]) + "." if meta["after"] else "")
           + (" " + "; ".join(meta["unsaid"]).capitalize() + "." if meta["unsaid"] else "")
           + " Left out: capacity or resource adequacy payments, the battery's capital and operating costs, degradation and outages, the battery's own "
           "node (the hub's price is used), and the effect of a fleet of batteries on prices, ancillary prices most of all.")
    chart = {"kind": "bars_free", "x": [r["month"] for r in rs], "x_label": f"Month, {meta['grid']}, modeled {dur}-hour battery {STRATEGIES[strat][0]}",
             "series": [{"name": "Modeled revenue, USD per MW of rated power", "type": "bar", "unit": "USD/MW",
                         "values": [round(n["usd_per_mw_" + r["month"]], 0) for r in rs]}],
             "y_left_label": "USD per MW in the month", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Modeled revenue in a month", "lowest, " + label(n["low_month"]), f"USD {fmt(n['low_usd_per_mw'], 0)}",
                                 "highest, " + label(n["high_month"]), f"USD {fmt(n['high_usd_per_mw'], 0)}", "per MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, battery_month_revenue). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str}).sort_values("month").reset_index(drop=True)
v = d["revenue_total_usd_per_mw"]
hi, lo = v.idxmax(), v.idxmin()
print("months=%%d" %% len(d))
print("first_month=%%s" %% d["month"].iloc[0])
print("last_month=%%s" %% d["month"].iloc[-1])
print("duration_hours=%%d" %% d["duration_hours"].iloc[0])
print("high_month=%%s" %% d["month"][hi])
print("high_usd_per_mw=%%.4f" %% v[hi])
print("low_month=%%s" %% d["month"][lo])
print("low_usd_per_mw=%%.4f" %% v[lo])
print("gap_usd_per_mw=%%.4f" %% (v[hi] - v[lo]))
if v[hi] > 0:
    print("low_below_high_pct=%%.6f" %% ((v[hi] - v[lo]) / v[hi] * 100))
print("sum_usd_per_mw=%%.4f" %% v.sum())
print("mean_usd_per_mw=%%.4f" %% v.mean())
for m, x in zip(d["month"], v):
    print("usd_per_mw_%%s=%%.4f" %% (m, x))
if "level_usd_per_mw" in d.columns:      # the question set the months against a level
    lv, way = float(d["level_usd_per_mw"].iloc[0]), d["way"].iloc[0]
    hit = {"above": v > lv, "below": v < lv, "at or above": v >= lv, "at or below": v <= lv}[way]
    print("level_usd_per_mw=%%.4f" %% lv)
    print("months_counted=%%d" %% hit.sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, battery_month_revenue: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring revenue_total_usd_per_mw revenue_energy_usd_per_mw revenue_ancillary_usd_per_mw days_held days_in_month duration_hours, replace force",
        "sort month",
        'display "months=" _N',
        'display "first_month=" month[1]',
        'display "last_month=" month[_N]',
        "summarize revenue_total_usd_per_mw",
        "local high = r(max)",
        "local low = r(min)",
        'display "high_usd_per_mw=" %14.4f `high\'',
        'display "low_usd_per_mw=" %14.4f `low\'',
        'display "gap_usd_per_mw=" %14.4f `high\' - `low\'',
        'display "low_below_high_pct=" %12.6f (`high\' - `low\') / `high\' * 100',
        'display "sum_usd_per_mw=" %14.4f r(sum)',
        'display "mean_usd_per_mw=" %14.4f r(mean)',
        "list month revenue_total_usd_per_mw",
        "sort revenue_total_usd_per_mw month",
        'display "low_month=" month[1]',
        "gsort -revenue_total_usd_per_mw month",
        'display "high_month=" month[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23019): conditions of the engine's list that this answer reads since it counts months against a level
CONDITIONS_READ = (r"at least \d[\d,]*", r"(?:greater|smaller) than")


# chain 910 (session 23021, the fifth twenty's e10): "from energy alone" was counted on energy and ancillary services together
AVOID = tuple(globals().get("AVOID", ())) + ("energy alone", "from energy", "energy revenue", "energy market alone", "ancillary alone",
                                             "without ancillary", "no ancillary")
# chain 910 (session 23063): a calendar year named is the year answer's (q_battery_year_revenue), which lists its twelve months too; this
# answer reads the last whole months only, and refused a year by its period
AVOID = AVOID + tuple(f" {y} " for y in range(2018, 2031))
