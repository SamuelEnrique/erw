"""Research answer: an ERCOT hub's prices by hour of the day, on the average day of a month, a year or a summer.

Chain 910 (session 23104, the twelfth thirty's ne03, a bank power trader's "On an average summer 2025 day, which hour carried the highest
day-ahead price at ERCOT's North hub?", given the summer's single highest hour by ercot_hub_price; and its ne01, "What was the average
day-ahead minus real-time spread at ERCOT's West hub in July 2025, by hour of the day?", taken by no answer). The same table, hub and period
as ercot_hub_price (ercot_all_hub_prices_history: day-ahead settlement point prices each hour, real-time each 15 minutes; a whole month,
year, or the summer of a year as June, July and August; 99 percent of the hours and intervals held), read by ercot_hub_price's own
compute. Each price is set on its Central prevailing clock hour (the hour it begins in), and each hour of the day is the mean of the
period's prices in it: the day-ahead hour's price, the real-time hour's four intervals. The spread of an hour is its day-ahead mean less
its real-time mean. The first sentence names the hour asked (the highest unless the lowest is asked) of the market asked (day-ahead,
real-time, or the spread when a gap or spread is asked; day-ahead when both or neither are), with its mean, and the other end; every
hour's figures are in the file and the reasoning.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, table_line

NAME = "ercot_hub_hour"
TITLE = "AN ERCOT HUB'S PRICES BY HOUR OF THE DAY"
ASKS = ("Which hour of the day carried the highest (or lowest) mean day-ahead or real-time price, or day-ahead less real-time spread, at an "
        "ERCOT trading hub over a whole month, a year, or the summer of a year?")
EXAMPLE = "On an average summer 2025 day, which hour carried the highest day-ahead price at ERCOT's North hub?"
# the engine's words keep a hyphen: "average day " with its space is the day, and never "average day-ahead"
DAY_WORDS = ("hour of the day", "hour of day", "hours of the day", " by hour ", "each hour of the day", "every hour of the day", "time of day",
             "average day ", "typical day ", "an average summer ", "a typical summer ", "an average winter ", "hourly profile", "hourly shape",
             "daily shape", "daily profile")
MATCH = [("ercot", "texas"), ("hub",), ("price", "usd", "$", "mwh", "gap", "spread", "day-ahead", "day ahead", "real-time", "real time"), DAY_WORDS]
AVOID = ("forecast", "future", "henry hub", "gas", "premium", "batter", "earn", "carbon", "node", "basis", "retail", "crude", "load zone",
         "curtail", "demand", "solar", "wind")
PLACES = {"ercot", "texas", "houston", "north", "south", "west"}
COVERS = {"price"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
CONDITIONS_READ = (r"\bsummers?\b",)
TABLES = ["ercot_all_hub_prices_history"]
TZ = "America/Chicago"
STRIP = re.compile(r"\b(?:on |in |for )?(?:an? |the )?(?:average|typical) (?:summer |winter )?(?:(?:19|20)\d\d )?day\b|"
                   r"\bby hour of (?:the )?day\b|\b(?:each|every) hour of (?:the )?day\b|\bhours? of (?:the )?day\b|\btime of day\b|"
                   r"\b(?:hourly|daily) (?:profile|shape)\b|\bby hour\b|\b(?:which|what) hour\b|\bhighest\b|\blowest\b", re.I)
CSV_NAME = "erw_2026_research_ercot_hub_hour.csv"


def _period_question(question):
    """The question without its hour-of-day words, for ercot_hub_price's reading of the hub and the period. "An average summer 2025 day"
    keeps its summer and its year."""
    q = question or ""
    m = re.search(r"\b(?:average|typical) (summer )?((?:19|20)\d\d )?day\b", q, re.I)
    keep = ((m.group(1) or "") + (m.group(2) or "")).strip() if m else ""
    q = STRIP.sub(" ", q)
    return (q + (" in " + keep if keep and keep.lower() not in q.lower() else "")).strip()


def compute(in_dir=None, question=None):
    import q_ercot_hub_price as hp
    ql = (question or "").lower()
    if re.search(r"\b(second|third|\d+(?:st|nd|rd|th))[- ](?:highest|lowest)\b|\btop (?:\d+|two|three|five)\b", ql):
        raise NoData("the question asks for a rank other than the first; this answer names the highest and the lowest hour of the day")
    rows, meta = hp.compute(in_dir, _period_question(question))
    lead = meta["lead"]
    market = "gap" if lead == "gap" else "rtm" if lead == "rtm" else "dam"
    for r in rows:
        t = pd.Timestamp(r["interval_start_utc"]).tz_convert(TZ)
        r["hour_central"] = t.hour
        r["date_central"] = t.strftime("%Y-%m-%d")
        for k in ("threshold_usd",):
            r.pop(k, None)
    low = bool(re.search(r"\b(lowest|cheapest|minimum|least|smallest|narrowest|most negative)\b", ql))
    days = len({r["date_central"] for r in rows if r["market"] == "day-ahead"})
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "hub": meta["hub"], "words": meta["words"], "label": meta["label"],
                  "market": market, "low": low, "days": days,
                  "asks": f"Which hour of the day carried the {'lowest' if low else 'highest'} mean {_what(market)} at {meta['words']} over {meta['label']}?"}


def _what(market):
    return {"dam": "day-ahead price", "rtm": "real-time price", "gap": "day-ahead less real-time spread"}[market]


def profile(rows):
    """{hour: (dam mean, rtm mean)} over the hours of the day."""
    d = pd.DataFrame(rows)
    m = d.groupby(["market", "hour_central"])["usd_mwh"].mean()
    hours = sorted(set(d["hour_central"]))
    return {h: (float(m.get(("day-ahead", h), float("nan"))), float(m.get(("real-time", h), float("nan")))) for h in hours}


def numbers(rows):
    p = profile(rows)
    out = {}
    for key, f in (("dam", lambda a, b: a), ("rtm", lambda a, b: b), ("gap", lambda a, b: a - b)):
        vals = {h: f(*v) for h, v in p.items()}
        hi = max(vals, key=lambda h: vals[h])
        lo = min(vals, key=lambda h: vals[h])
        out.update({f"{key}_high_hour": hi, f"{key}_high_usd": round(vals[hi], 4), f"{key}_low_hour": lo, f"{key}_low_usd": round(vals[lo], 4)})
    return out


def _hour(h):
    return f"{h:02d}:00"


def card(rows, meta, n):
    k, what = meta["market"], _what(meta["market"])
    hi = f"the hour beginning {_hour(n[k + '_high_hour'])} Central, USD {fmt(n[k + '_high_usd'], 2)} per MWh"
    lo = f"the hour beginning {_hour(n[k + '_low_hour'])}, USD {fmt(n[k + '_low_usd'], 2)}"
    if meta["low"]:
        hi, lo = (f"the hour beginning {_hour(n[k + '_low_hour'])} Central, USD {fmt(n[k + '_low_usd'], 2)} per MWh",
                  f"the hour beginning {_hour(n[k + '_high_hour'])}, USD {fmt(n[k + '_high_usd'], 2)}")
    sub = (f"On the average day of {meta['label']} at {meta['words']}, the mean {what} was {'lowest' if meta['low'] else 'highest'} in {hi}, "
           f"and {'highest' if meta['low'] else 'lowest'} in {lo}, over {meta['days']} days")
    p = profile(rows)
    each = "; ".join(f"{_hour(h)} USD {fmt(a, 2)} day-ahead, {fmt(b, 2)} real-time" for h, (a, b) in p.items())
    why = (f"ERCOT's settlement point prices at {meta['words']} (ercot_all_hub_prices_history), each price set on the Central prevailing clock hour "
           f"it begins in, over {meta['label']}: the day-ahead price of each hour and the mean of the four 15-minute real-time intervals, averaged "
           "over the days, hour by hour" + ("; the spread is the day-ahead mean less the real-time mean" if k == "gap" else "")
           + f". Each hour of the day: {each}.")
    vals = [a if k == "dam" else b if k == "rtm" else a - b for a, b in p.values()]
    chart = {"kind": "bars_free", "x": [_hour(h) for h in p], "x_label": "Hour beginning, Central time",
             "series": [{"name": f"Mean {what}, USD per MWh", "type": "bar", "unit": "USD/MWh", "values": vals}],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Mean {what}", _hour(n[k + "_low_hour"]), f"USD {fmt(n[k + '_low_usd'], 2)}", _hour(n[k + "_high_hour"]),
                                 f"USD {fmt(n[k + '_high_usd'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_hub_hour). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
m = d.groupby(["market", "hour_central"])["usd_mwh"].mean().unstack(0)
for key, s in (("dam", m["day-ahead"]), ("rtm", m["real-time"]), ("gap", m["day-ahead"] - m["real-time"])):
    print("%%s_high_usd=%%.4f" %% (key, s.max()))
    print("%%s_low_usd=%%.4f" %% (key, s.min()))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_hub_hour: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd_mwh hour_central, replace force",
        'gen dam = usd_mwh if market == "day-ahead"',
        'gen rtm = usd_mwh if market == "real-time"',
        "collapse (mean) dam rtm, by(hour_central)",
        "gen gap = dam - rtm",
        "foreach v in dam rtm gap {",
        "    summarize `v'",
        '    display "`v\'_high_usd=" %12.4f r(max)',
        '    display "`v\'_low_usd=" %12.4f r(min)',
        "}",
    ])


SOURCE_PATH = os.path.abspath(__file__)
