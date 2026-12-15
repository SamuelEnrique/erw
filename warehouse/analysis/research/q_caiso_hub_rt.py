"""Research answer: CAISO's real-time price at one of its trading hubs over a year, a span of months or a month: how often it was below zero,
its mean, and its highest and lowest 15-minute interval, with the day-ahead hours below zero beside.

Chain 910 (session 23113, the twelfth thirty's nd01, an early-stage investor's "Over March to May 2025, how often was NP15's real-time price
below zero in CAISO?", given no answer: the CAISO hub answer reads the day-ahead price only and leaves real-time out). CAISO's real-time
prices as the warehouse holds them (iso_hub_prices_history, variable lmp_rtm_15m_mean: each the mean of the three 5-minute real-time dispatch
prices of a quarter hour, OASIS PRC_INTVL_LMP) at SP15, NP15 and ZP26 (SP15 when the question names CAISO alone, said so), and the day-ahead
hourly price (lmp_dam) beside. The period is the year named, a span of months named with its year ("March to May 2025"), or one month with
its year; with none, the latest whole year held. Periods are on California's local standard time (UTC-8), as the day-ahead hub answer reads
them. A period is read only when it is over in the table and 99 percent of its quarter hours are held; a quarter hour not held is not filled.
Below zero is counted three ways, as the ERCOT hub answer counts it: the 15-minute intervals, the clock hours holding at least one, and the
clock hours whose mean was below zero.
"""

import calendar
import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, month_span, named_month, read_table, table_line

NAME = "caiso_hub_rt"
TITLE = "A CAISO HUB'S REAL-TIME PRICE"
ASKS = ("How often was the real-time price at CAISO's SP15, NP15 or ZP26 hub below zero over a year, a span of months or a month, and what "
        "was its mean, its highest and lowest 15-minute interval?")
EXAMPLE = "Over March to May 2025, how often was NP15's real-time price below zero in CAISO?"
MATCH = [("sp15", "np15", "zp26", "caiso"), ("real-time", "real time", "realtime", " rtm "),
         ("price", "lmp", "negative", "below zero", "$", "mwh", "highest", "lowest", "average", "mean")]
AVOID = ("forecast", "predict", "curtail", "batter", "spread", "premium", "gap", "basis", "carbon", "co2", "emission", "load", "demand",
         "day-ahead premium", "earn", "revenue", "above $", "above usd", "over $", "more than $", "below $", "under $", "hour of the day",
         "hours of the day", "time of day", " am ", " pm ", "noon", "midnight", "by month", "each month", "which month")
PLACES = {"caiso", "california", "northern california", "southern california"}
COVERS = {"price", "cost"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["iso_hub_prices_history"]
READS = {"iso_hub_prices_history": ["CAISO"]}      # CAISO's rows alone; ISO-NE, MISO and NYISO are held under a license the ERW does not have
HUBS = {"sp15": "TH_SP15_GEN-APND", "np15": "TH_NP15_GEN-APND", "zp26": "TH_ZP26_GEN-APND"}
LOCAL = pd.Timedelta(hours=8)      # California's local standard time, UTC-8
FLOOR = 0.99
NEGATIVE = re.compile(r" (below zero|negative|under zero|less than zero|sub ?zero) ")
CSV_NAME = "erw_2026_research_caiso_hub_rt.csv"


def _period(question):
    """(first local day, day after the last, words, kind) or None when no period is named."""
    span = month_span(question)
    if span:
        a, b, _, words = span
        y, m = int(b[:4]), int(b[5:])
        end = pd.Timestamp(y + (m == 12), m % 12 + 1, 1)
        return pd.Timestamp(a + "-01"), end, words, f"the months named, {words}"
    mo = named_month(question)
    if mo:
        y, m = int(mo[:4]), int(mo[5:])
        return pd.Timestamp(y, m, 1), pd.Timestamp(y + (m == 12), m % 12 + 1, 1), f"{calendar.month_name[m]} {y}", f"the month named, {calendar.month_name[m]} {y}"
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, one span of months or one month")
    if years:
        y = int(years[0])
        return pd.Timestamp(y, 1, 1), pd.Timestamp(y + 1, 1, 1), str(y), f"the year named, {y}"
    return None


def compute(in_dir=None, question=None):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    named = [h for h in HUBS if h in q]
    if len(named) > 1:
        raise NoData("the question names more than one CAISO hub; this answer reads one")
    hub = named[0] if named else "sp15"
    node = HUBS[hub]
    d = read_table(TABLES[0], in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == "caiso:" + node) & c["variable"].isin(["lmp_rtm_15m_mean", "lmp_dam"]))
    if d.empty:
        raise NoData(f"no prices of CAISO's {hub.upper()} hub are held")
    d = d.drop_duplicates(["variable", "ts_utc"])
    d["t"] = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.tz_localize(None) - LOCAL
    rt = d[d["variable"] == "lmp_rtm_15m_mean"]
    newest = rt["t"].max()
    p = _period(question)
    if p is None:
        y = (newest + pd.Timedelta(minutes=15)).year - 1
        p = (pd.Timestamp(y, 1, 1), pd.Timestamp(y + 1, 1, 1), str(y), f"no period was named: the latest whole year held, {y}")
    start, end, words, kind = p
    if newest + pd.Timedelta(minutes=15) < end:
        raise NoData(f"{words} is not over in the table (its newest real-time interval held starts {newest:%Y-%m-%d %H:%M}, California standard time)")
    if rt["t"].min() > start:
        raise NoData(f"{words} is not held whole: the table's real-time prices of {hub.upper()} start {rt['t'].min():%Y-%m-%d} (California standard time)")
    g = d[(d["t"] >= start) & (d["t"] < end)]
    need = int((end - start) / pd.Timedelta(minutes=15))
    have = int((g["variable"] == "lmp_rtm_15m_mean").sum())
    if have < FLOOR * need:
        raise NoData(f"{words} holds {have:,} of its {need:,} real-time quarter hours at {hub.upper()}, under 99 percent; it is not read")
    rows = [{"market": "real-time" if r.variable == "lmp_rtm_15m_mean" else "day-ahead", "interval_start_utc": r.ts_utc, "usd_mwh": float(r.value),
             "hub": node, "table": TABLES[0], "read": r.retrieved_at} for r in g.sort_values("ts_utc").itertuples()]
    if not any(r["market"] == "day-ahead" for r in rows):
        raise NoData(f"no day-ahead hours of {hub.upper()} are held for {words}")
    lead = "negative" if NEGATIVE.search(q) else "mean"
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "hub": hub.upper(), "words": words, "kind": kind, "need": need, "lead": lead,
                  "caiso_alone": not named,
                  "asks": f"How often was the real-time price at CAISO's {hub.upper()} hub below zero over {words}, and what was its mean? ({kind})"}


def numbers(rows):
    r_ = [r for r in rows if r["market"] == "real-time"]
    d = [r for r in rows if r["market"] == "day-ahead"]
    hours = {}
    for r in r_:
        hours.setdefault(r["interval_start_utc"][:13], []).append(r["usd_mwh"])
    hi = max(r_, key=lambda x: x["usd_mwh"])      # a tie goes to the earliest interval
    lo = min(r_, key=lambda x: x["usd_mwh"])
    return {"rtm_intervals": len(r_), "rtm_negative_intervals": sum(1 for r in r_ if r["usd_mwh"] < 0),
            "rtm_hours_any_negative": sum(1 for v in hours.values() if min(v) < 0),
            "rtm_hours_mean_negative": sum(1 for v in hours.values() if sum(v) / len(v) < 0),
            "rtm_mean_usd": sum(r["usd_mwh"] for r in r_) / len(r_), "rtm_max_usd": hi["usd_mwh"], "rtm_max_interval_utc": hi["interval_start_utc"],
            "rtm_min_usd": lo["usd_mwh"], "rtm_min_interval_utc": lo["interval_start_utc"],
            "dam_hours": len(d), "dam_hours_negative": sum(1 for r in d if r["usd_mwh"] < 0), "dam_mean_usd": sum(r["usd_mwh"] for r in d) / len(d)}


def _when(utc):
    t = pd.Timestamp(utc).tz_localize(None) - LOCAL
    return f"{t.day} {t:%B %Y}, {t:%H:%M}"


def card(rows, meta, n):
    h, w = meta["hub"], meta["words"]
    share = 100 * n["rtm_negative_intervals"] / n["rtm_intervals"]
    neg = (f"the real-time price at CAISO's {h} hub was below zero in {fmt(n['rtm_negative_intervals'], 0)} of its {fmt(n['rtm_intervals'], 0)} "
           f"15-minute intervals ({fmt(share, 1)}%): {fmt(n['rtm_hours_any_negative'], 0)} clock hours held at least one such interval, and in "
           f"{fmt(n['rtm_hours_mean_negative'], 0)} the hour's mean was below zero; the day-ahead price was below zero in "
           f"{fmt(n['dam_hours_negative'], 0)} of {fmt(n['dam_hours'], 0)} hours")
    mean = (f"the real-time price at CAISO's {h} hub averaged USD {fmt(n['rtm_mean_usd'], 2)} per MWh, against USD {fmt(n['dam_mean_usd'], 2)} "
            "day-ahead")
    if meta["lead"] == "negative":
        sub = f"Over {w}, {neg}. It averaged USD {fmt(n['rtm_mean_usd'], 2)} per MWh in real time"
    else:
        sub = f"Over {w}, {mean}; it was below zero in {fmt(n['rtm_negative_intervals'], 0)} of its {fmt(n['rtm_intervals'], 0)} 15-minute intervals"
    if meta["caiso_alone"]:
        sub += "; the question names no hub, so SP15 is read"
    why = (f"CAISO's real-time prices at {h} (iso_hub_prices_history, lmp_rtm_15m_mean: each the mean of the three 5-minute real-time dispatch "
           f"prices of a quarter hour, OASIS PRC_INTVL_LMP) and its day-ahead hourly prices (lmp_dam), over {meta['kind']}, on California's "
           f"local standard time (UTC-8). A period is read only when it is over in the table and 99 percent of its quarter hours are held "
           f"({fmt(n['rtm_intervals'], 0)} of {fmt(meta['need'], 0)} here); a quarter hour not held is not filled. Its highest interval was USD "
           f"{fmt(n['rtm_max_usd'], 2)} on {_when(n['rtm_max_interval_utc'])} and its lowest USD {fmt(n['rtm_min_usd'], 2)} on "
           f"{_when(n['rtm_min_interval_utc'])} (a tie: the earliest). The mean is of the intervals, not weighted by load.")
    chart = {"kind": "bars_free", "x": ["15-minute intervals", "clock hours with one", "clock hours by mean", "day-ahead hours"],
             "x_label": f"CAISO {h}, {w}: below zero",
             "series": [{"name": "Count below zero", "type": "bar", "unit": "count",
                         "values": [n["rtm_negative_intervals"], n["rtm_hours_any_negative"], n["rtm_hours_mean_negative"], n["dam_hours_negative"]]}],
             "y_left_label": "count", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"CAISO {h}, {w}", "real-time intervals below zero", fmt(n["rtm_negative_intervals"], 0), "mean real-time price",
                                 f"USD {fmt(n['rtm_mean_usd'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, caiso_hub_rt). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
rt = d[d["market"] == "real-time"].assign(h=lambda x: x["interval_start_utc"].str[:13])
da = d[d["market"] == "day-ahead"]
print("rtm_intervals=%%d" %% len(rt))
print("rtm_negative_intervals=%%d" %% (rt["usd_mwh"] < 0).sum())
print("rtm_hours_any_negative=%%d" %% rt.loc[rt["usd_mwh"] < 0, "h"].nunique())
print("rtm_hours_mean_negative=%%d" %% (rt.groupby("h")["usd_mwh"].mean() < 0).sum())
print("rtm_mean_usd=%%.4f" %% rt["usd_mwh"].mean())
print("rtm_max_usd=%%.4f" %% rt["usd_mwh"].max())
print("rtm_min_usd=%%.4f" %% rt["usd_mwh"].min())
print("dam_hours=%%d" %% len(da))
print("dam_hours_negative=%%d" %% (da["usd_mwh"] < 0).sum())
print("dam_mean_usd=%%.4f" %% da["usd_mwh"].mean())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, caiso_hub_rt: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd_mwh, replace force",
        'count if market == "real-time"',
        'display "rtm_intervals=" r(N)',
        'count if market == "real-time" & usd_mwh < 0',
        'display "rtm_negative_intervals=" r(N)',
        'summarize usd_mwh if market == "real-time"',
        'display "rtm_mean_usd=" %12.4f r(mean)',
        'display "rtm_max_usd=" %12.4f r(max)',
        'display "rtm_min_usd=" %12.4f r(min)',
        'count if market == "day-ahead"',
        'display "dam_hours=" r(N)',
        'count if market == "day-ahead" & usd_mwh < 0',
        'display "dam_hours_negative=" r(N)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23122, the thirteenth thirty's oe01, a bank power trader's "What was the average real-time price at SP15 from 6 p.m. to
# 9 p.m. Pacific across July 2025?", given the whole month). A daily window between two whole clock hours (read as the flat-load answer reads
# one, q_flat_load_dollars_tons._window) keeps the quarter hours and the day-ahead hours that start inside it, on California's standard time,
# UTC-8 all year, said so in the sentence; the window must hold 99 percent of its quarter hours over the period
from q_flat_load_dollars_tons import _window as _window_122
_compute_122 = compute
_card_122 = card


def compute(in_dir=None, question=None):      # noqa: F811
    w = _window_122(question)
    rows, meta = _compute_122(in_dir, question)
    if not w:
        return rows, meta

    def local(utc):
        return pd.Timestamp(utc[:19]) - LOCAL
    rows = [r for r in rows if local(r["interval_start_utc"]).hour in w["hours"]]
    p = _period(question)
    n_days = int((p[1] - p[0]) / pd.Timedelta(days=1)) if p else len({local(r["interval_start_utc"]).date() for r in rows})
    need = n_days * len(w["hours"]) * 4
    have = sum(1 for r in rows if r["market"] == "real-time")
    if have < FLOOR * need:
        raise NoData(f"{meta['words']} holds {have:,} of the {need:,} real-time quarter hours {w['words']} at {meta['hub']}, under 99 percent; it is not read")
    if not any(r["market"] == "day-ahead" for r in rows):
        raise NoData(f"no day-ahead hours of {meta['hub']} {w['words']} are held for {meta['words']}")
    meta.update({"need": need, "window": w["words"], "window_hours": len(w["hours"]),
                 "asks": meta["asks"].replace(f" over {meta['words']},", f" over {meta['words']}, {w['words']} each day,")})
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_122(rows, meta, n)
    if not meta.get("window"):
        return out
    said = f"Over {meta['words']}, "
    out["subtitle"] = out["subtitle"].replace(said, f"Over {meta['words']}, {meta['window']} each day on Pacific standard time (UTC-8 all year), ", 1)
    out["why"] += (f" Only the quarter hours and day-ahead hours that start {meta['window']} on Pacific standard time are read, "
                   f"{fmt(meta['window_hours'], 0)} hours a day; on days of daylight saving time the clocks on the wall read an hour later.")
    return out
