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


# chain 910 (session 23160, the fifteenth thirty's qe02, a bank power trader's "In 2025, in how many hours did SP15's real-time price settle
# above its day-ahead price for the same hour?", given the year's means and the intervals below zero). Real time asked above (or below) day-ahead
# sets each clock hour's real-time price, the mean of its four 15-minute means, against the day-ahead price of the same hour, and counts the
# hours on each side and the ties; an hour that lacks a quarter hour or its day-ahead price is not paired, and the count of those is given. The
# 15-minute intervals above the day-ahead price of their hour are counted beside. A level ("more than $10 above") stays refused (AVOID)
VS_DA_160 = re.compile(r"\b(?:above|over|higher than|exceed\w*|greater than|top\w*|below|under|lower than|beneath)\b[a-z0-9 ',-]{0,30}?\bday[- ]?ahead\b",
                       re.IGNORECASE)
_compute_160 = compute
_numbers_160 = numbers
_card_160 = card


def compute(in_dir=None, question=None):      # noqa: F811
    m = VS_DA_160.search(question or "")
    rows, meta = _compute_160(in_dir, question)
    if not m:
        return rows, meta
    side = "below" if re.match(r"(?:below|under|lower than|beneath)", m.group(0), re.IGNORECASE) else "above"
    # the engine's words drop "$", so the AVOID "more than $" never meets the question: a margin is refused here, by name
    if re.search(r"(?:\$|\busd\s*)\s*\d|\b\d[\d,.]*\s*(?:dollars?|usd)\b", question or "", re.IGNORECASE):
        raise NoData(f"the question asks for real time {side} day-ahead by a margin in dollars; this answer counts the hours real time was {side} "
                     "the same hour's day-ahead price, by any margin, and gives the mean gap")
    rows = [dict(r, vs_da=side) for r in rows]
    meta.update({"vs_da": side, "asks": f"In how many hours over {meta['words']} was the real-time price at CAISO's {meta['hub']} hub {side} its "
                                         f"day-ahead price for the same hour? ({meta['kind']})"})
    return rows, meta


def _pairs_160(rows):
    rt, da = {}, {}
    for r in rows:
        h = r["interval_start_utc"][:13]
        if r["market"] == "real-time":
            rt.setdefault(h, []).append(r["usd_mwh"])
        else:
            da[h] = r["usd_mwh"]
    return {h: (sum(v) / 4, da[h], v) for h, v in rt.items() if len(v) == 4 and h in da}, len(set(rt) | set(da))


def numbers(rows):      # noqa: F811
    out = _numbers_160(rows)
    if rows and rows[0].get("vs_da"):
        pairs, hours = _pairs_160(rows)
        out.update({"paired_hours": len(pairs), "unpaired_hours": hours - len(pairs),
                    "rt_above_da_hours": sum(1 for a, b, _ in pairs.values() if a > b),
                    "rt_below_da_hours": sum(1 for a, b, _ in pairs.values() if a < b),
                    "rt_equal_da_hours": sum(1 for a, b, _ in pairs.values() if a == b),
                    "rt_above_da_intervals": sum(1 for _, b, v in pairs.values() for x in v if x > b),
                    "paired_intervals": 4 * len(pairs),
                    "rt_less_da_mean_usd": round(sum(a - b for a, b, _ in pairs.values()) / len(pairs), 6) if pairs else None})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_160(rows, meta, n)
    side = meta.get("vs_da")
    if not side:
        return out
    h, w = meta["hub"], meta["words"]
    first = (n["rt_above_da_hours"], "above") if side == "above" else (n["rt_below_da_hours"], "below")
    other = (n["rt_below_da_hours"], "below") if side == "above" else (n["rt_above_da_hours"], "above")
    lead = (f"Over {w}" + (f", {meta['window']} each day on Pacific standard time (UTC-8 all year)" if meta.get("window") else "")
            + f", the real-time price at CAISO's {h} hub was {first[1]} its day-ahead price for the same hour in {fmt(first[0], 0)} of "
            f"{fmt(n['paired_hours'], 0)} hours, and {other[1]} it in {fmt(other[0], 0)}"
            + (f" (equal in {fmt(n['rt_equal_da_hours'], 0)})" if n["rt_equal_da_hours"] else "")
            + f"; on average real time ran USD {fmt(abs(n['rt_less_da_mean_usd']), 2)} per MWh {'above' if n['rt_less_da_mean_usd'] >= 0 else 'below'} "
            f"day-ahead. Of the {fmt(n['paired_intervals'], 0)} 15-minute intervals of those hours, {fmt(n['rt_above_da_intervals'], 0)} were above "
            "their hour's day-ahead price")
    if meta.get("caiso_alone"):
        lead += "; the question names no hub, so SP15 is read"
    out["subtitle"] = lead
    out["why"] += (" An hour's real-time price is the mean of its four 15-minute means; it is set against the day-ahead price of the same hour, "
                   f"and an hour lacking a quarter hour or its day-ahead price is not paired ({fmt(n['unpaired_hours'], 0)} here).")
    out["chart"] = {"kind": "bars_free", "x": ["real time above day-ahead", "real time below day-ahead", "equal"],
                    "x_label": f"CAISO {h}, {w}: clock hours", "y_left_label": "hours", "decimals": 0,
                    "series": [{"name": "Hours", "type": "bar", "unit": "count",
                                "values": [n["rt_above_da_hours"], n["rt_below_da_hours"], n["rt_equal_da_hours"]]}]}
    out["callouts"] = [callout(f"CAISO {h}, {w}", f"hours real time {first[1]} day-ahead", fmt(first[0], 0), "of hours paired",
                               fmt(n["paired_hours"], 0))]
    return out


PY = PY + '''if "vs_da" in d.columns:      # session 23160: each clock hour's real-time mean against the same hour's day-ahead price
    rt4 = rt.groupby("h")["usd_mwh"].agg(["mean", "count"])
    da1 = da.assign(h=lambda x: x["interval_start_utc"].str[:13]).set_index("h")["usd_mwh"]
    p = rt4[rt4["count"] == 4].join(da1.rename("da"), how="inner")
    print("paired_hours=%d" % len(p))
    print("unpaired_hours=%d" % (len(set(rt["h"]) | set(da1.index)) - len(p)))
    print("rt_above_da_hours=%d" % (p["mean"] > p["da"]).sum())
    print("rt_below_da_hours=%d" % (p["mean"] < p["da"]).sum())
    print("rt_equal_da_hours=%d" % (p["mean"] == p["da"]).sum())
    q = rt[rt["h"].isin(p.index)].join(p["da"], on="h")
    print("rt_above_da_intervals=%d" % (q["usd_mwh"] > q["da"]).sum())
    print("paired_intervals=%d" % len(q))
    print("rt_less_da_mean_usd=%.6f" % (p["mean"] - p["da"]).mean())
'''


# chain 910 (session 23161, found while mending qe02): the engine's words drop "$", so this answer's AVOID words "above $", "over $", "more than
# $", "below $" and "under $" never meet a question, and "how often was SP15's real-time price above $100?" was given the means and the
# intervals below zero. A price level in dollars is refused here by name, whatever the question's other words; the day-ahead hub answer
# (hub_price_year) counts a day-ahead hub's hours past a level
LEVEL_161 = re.compile(r"(?:\$|\busd\s*)\s*-?\d|\b\d[\d,.]*\s*(?:dollars?|usd)\b", re.IGNORECASE)
_compute_161 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    if LEVEL_161.search(question or "") and not VS_DA_160.search(question or ""):
        raise NoData("the question names a price level in dollars; this answer counts a CAISO hub's real-time intervals below zero and gives its "
                     "mean, and no count of real-time intervals past another level")
    return _compute_161(in_dir, question)


# chain 910 (session 23192, the seventeenth thirty's sd03, an early-stage investor's "During 2025, what was SP15's cheapest month for real-time
# power on average?", given the year's mean). The months of the period named (a year, or a span of months) are ranked by the hub's mean
# real-time price, each the plain mean of the month's 15-minute intervals on California standard time (UTC-8, the clock this answer keeps);
# the cheapest leads, or the dearest when only it is asked, and every month's mean is given. "Which month", "by month" and "each month" leave
# AVOID. One month named is not ranked (refused by name)
MONTH_RANK_192 = re.compile(r"\b(?:cheapest|dearest|lowest|highest|least expensive|most expensive|priciest|costliest)(?:[- ]priced)? months?\b|"
                            r"\b(?:which|what) months?\b|\bby month\b|\beach month\b|\bevery month\b|\bmonth by month\b", re.IGNORECASE)
AVOID = tuple(a for a in AVOID if a not in ("by month", "each month", "which month"))
# "cheapest in real time" names the price by its words: they join the third group
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("cheapest", "dearest", "most expensive", "least expensive", "priciest", "costliest")]
_compute_192 = compute
_numbers_192 = numbers
_card_192 = card


def compute(in_dir=None, question=None):      # noqa: F811
    asked = MONTH_RANK_192.search(question or "") is not None
    rows, meta = _compute_192(in_dir, question)
    if not asked:
        return rows, meta
    for r in rows:
        r["month"] = (pd.Timestamp(r["interval_start_utc"]).tz_localize(None) - LOCAL).strftime("%Y-%m") if r["market"] == "real-time" else None
    if len({r["month"] for r in rows if r["month"]}) < 2:
        raise NoData(f"the question asks which month, and names one month, {meta['words']}; this answer ranks the months of a year or a span of months")
    ql = (question or "").lower()
    high = re.search(r"\b(?:dearest|highest|most expensive|priciest|costliest)\b", ql)
    low = re.search(r"\b(?:cheapest|lowest|least expensive)\b", ql)
    meta["month_lead"] = "high" if high and not low else "low"
    return rows, meta


def numbers(rows):      # noqa: F811
    n = _numbers_192(rows)
    by = {}
    for r in rows:
        if r.get("month"):
            by.setdefault(r["month"], []).append(r["usd_mwh"])
    if not by:
        return n
    means = {m: sum(v) / len(v) for m, v in sorted(by.items())}
    lo, hi = min(means, key=means.get), max(means, key=means.get)
    n.update({"months": len(means), "month_low": lo, "month_low_usd": round(means[lo], 4), "month_low_intervals": len(by[lo]),
              "month_high": hi, "month_high_usd": round(means[hi], 4), "month_high_intervals": len(by[hi])})
    for m, v in means.items():
        n[f"rtm_mean_{m.replace('-', '_')}"] = round(v, 4)
    return n


def card(rows, meta, n):      # noqa: F811
    out = _card_192(rows, meta, n)
    if not meta.get("month_lead") or "month_low" not in n:
        return out
    name = lambda m: f"{calendar.month_name[int(m[5:])]} {m[:4]}"      # noqa: E731
    first, second = ("low", "high") if meta["month_lead"] == "low" else ("high", "low")
    word = {"low": "lowest", "high": "highest"}
    out["subtitle"] = (f"Over {meta['words']}, the real-time price at CAISO's {meta['hub']} hub averaged {word[first]} in {name(n['month_' + first])}, USD "
                       f"{fmt(n['month_' + first + '_usd'], 2)} per MWh (the mean of its {fmt(n['month_' + first + '_intervals'], 0)} 15-minute "
                       f"intervals), and {word[second]} in {name(n['month_' + second])}, USD {fmt(n['month_' + second + '_usd'], 2)}; over the "
                       f"period, USD {fmt(n['rtm_mean_usd'], 2)}" + ("; the question names no hub, so SP15 is read" if meta["caiso_alone"] else ""))
    keys = sorted(k for k in n if re.fullmatch(r"rtm_mean_\d{4}_\d\d", k))
    out["why"] = ("By month, USD per MWh, each the mean of the month's real-time intervals on California standard time: "
                  + "; ".join(f"{calendar.month_abbr[int(k[-2:])]} {k[9:13]} {fmt(n[k], 2)}" for k in keys) + ". " + out["why"])
    return out


PY = PY + '''if "month" in d.columns and d["month"].notna().any():      # session 23192: the months ranked by their mean real-time price
    m = d[d["market"] == "real-time"].groupby("month")["usd_mwh"].mean()
    print("months=%d" % len(m))
    print("month_low_usd=%.4f" % m.min())
    print("month_high_usd=%.4f" % m.max())
    for k, v in m.items():
        print("rtm_mean_%s=%.4f" % (k.replace("-", "_"), v))
'''
