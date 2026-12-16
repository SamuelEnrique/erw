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


# chain 910 (session 23162, the fifteenth thirty's qa04, a battery operator's "Across 2025, at which hour of the day was the West hub's day-ahead
# price lowest on average, and what was ERCOT's grid CO2 rate in tons per MWh in that hour?", given the hour without the rate). The rows come
# through ercot_hub_price's compute, which carries ERCOT's average CO2 rate on each day-ahead hour when CO2 is asked (session 23143: EIA-930's
# carbon_intensity_hourly for ERCOT's balancing authority, kg per MWh). The rate of an hour of the day is the plain mean over the period's days
# of that clock hour's rate, given for the highest and the lowest hour of each market when it is held on 95 percent of those days (the
# flat-load answer's floor); under it the count is said and no rate is given. The first sentence gives the rate of the hour it names
_numbers_162 = numbers
_card_162 = card
FLOOR_162 = 0.95


def _co2_by_hour_162(rows):
    by = {}
    for r in rows:
        if r["market"] == "day-ahead":
            by.setdefault(r["hour_central"], []).append(r.get("co2_kg_mwh"))
    return {h: ([v for v in vs if v is not None and v == v], len(vs)) for h, vs in by.items()}


def numbers(rows):      # noqa: F811
    out = _numbers_162(rows)
    if not rows or "co2_kg_mwh" not in rows[0]:
        return out
    c = _co2_by_hour_162(rows)
    for key in ("dam", "rtm", "gap"):
        for end in ("high", "low"):
            held, days = c.get(out[f"{key}_{end}_hour"], ([], 0))
            out[f"{key}_{end}_co2_days_held"] = len(held)
            out[f"{key}_{end}_co2_days"] = days
            if held and len(held) >= FLOOR_162 * days:
                out[f"{key}_{end}_co2_kg_mwh"] = round(sum(held) / len(held), 6)
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_162(rows, meta, n)
    k = meta["market"]
    if f"{k}_high_co2_days" not in n:
        return out
    end = "low" if meta["low"] else "high"
    h = n[f"{k}_{end}_hour"]
    rate = n.get(f"{k}_{end}_co2_kg_mwh")
    if rate is None:
        out["subtitle"] += (f". ERCOT's CO2 rate in that hour is not given: EIA-930 holds it on {fmt(n[f'{k}_{end}_co2_days_held'], 0)} of the "
                            f"{fmt(n[f'{k}_{end}_co2_days'], 0)} days, under the 95 percent this answer needs")
    else:
        out["subtitle"] += (f". In that hour ERCOT's grid emitted on average {fmt(rate / 1000, 3)} tonnes of CO2 per MWh ({fmt(rate, 1)} kg), the "
                            f"plain mean over the {fmt(n[f'{k}_{end}_co2_days_held'], 0)} days whose rate is held, of {fmt(n[f'{k}_{end}_co2_days'], 0)}")
    other = "high" if end == "low" else "low"
    o = n.get(f"{k}_{other}_co2_kg_mwh")
    out["why"] += (" ERCOT's average CO2 rate is EIA-930's for its balancing authority (carbon_intensity_hourly, intensity_demand), each day's "
                   "rate in that clock hour, the plain mean over the days, not weighted by demand; it is the grid's average, not a marginal rate"
                   + (f"; in the hour beginning {_hour(n[f'{k}_{other}_hour'])} it was {fmt(o, 1)} kg per MWh" if o is not None else "") + ".")
    return out


_compute_162 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_162(in_dir, question)
    if rows and "co2_kg_mwh" in rows[0]:
        from q_flat_load_dollars_tons import CI_TABLE
        meta["tables"] = list(meta["tables"]) + [table_line(CI_TABLE, in_dir)]
    return rows, meta


PY = PY + '''if "co2_kg_mwh" in d.columns:      # session 23162: ERCOT's average CO2 rate in the hours of the day named
    c = d[d["market"] == "day-ahead"].groupby("hour_central")["co2_kg_mwh"].agg(["mean", "count", "size"])
    for key, s in (("dam", m["day-ahead"]), ("rtm", m["real-time"]), ("gap", m["day-ahead"] - m["real-time"])):
        for end, h in (("high", s.idxmax()), ("low", s.idxmin())):
            print("%s_%s_co2_days_held=%d" % (key, end, c.loc[h, "count"]))
            print("%s_%s_co2_days=%d" % (key, end, c.loc[h, "size"]))
            if c.loc[h, "count"] >= 0.95 * c.loc[h, "size"] and c.loc[h, "count"] > 0:
                print("%s_%s_co2_kg_mwh=%.6f" % (key, end, c.loc[h, "mean"]))
'''


# chain 910 (session 23203, the seventeenth thirty's sa03, "For a battery at ERCOT's South hub, which clock hour carried the dearest mean
# real-time settlement across July 2025?", taken by no answer). The battery there is who asks, not what is asked: "batter" kept every
# battery owner's question away. It now keeps away a question about a battery's own figures (what it earns, charges, holds, how many
# there are) and not one that names a battery only as who asks. "Clock hour" is an hour of the day, and "settlement" a price
AVOID = tuple(a for a in AVOID if a != "batter") + (
    "batteries", "battery storage", "battery capacity", "battery fleet", "battery revenue", "battery spread", "battery arbitrage",
    "battery would", "battery could", "battery make", "battery made", "battery charg", "battery discharg", "battery cycl", "battery s ",
    "mw battery", "mwh battery", "hour battery", "battery earn", "battery capture", "battery dispatch", "of a battery", "battery operating",
    "battery have", "battery has", "battery had")
MATCH = [MATCH[0], MATCH[1], tuple(MATCH[2]) + ("settlement", "settled"), tuple(MATCH[3]) + ("clock hour",)]
