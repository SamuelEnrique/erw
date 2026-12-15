"""Research answer: a load that runs only in a daily window, set against the same load in every hour, at day-ahead prices.

Chain 910 (15 December 2026, session 23065, the seventh thirty's ic03). "What would a 100 MW load that ran only from 10 p.m. to 6 a.m.
have paid for day-ahead energy in ERCOT in 2025, against a load in every hour?" was given the window's dollars alone
(flat_load_dollars_tons), and the comparison it asks for was dropped. This answer reads the two together, on the same days and the same
clock: the window's hours and every hour of the period, each grid's hours on its own standard time all year (the convention of
flat_load_dollars_tons for a window: Central standard time for ERCOT and SPP, Pacific for CAISO), at the day-ahead hourly price the
flat-load answers read (ERCOT's hub average HB_HUBAVG; the plain mean of CAISO's SP15 and NP15; of SPP's North and South hubs). The
window's hours and the price helpers are flat_load_dollars_tons's own. A grid is kept when it holds a price in 95 percent of the
period's hours and of the window's; two grids are compared over the hours both hold.

The like figure is the price per MWh: the window takes fewer MWh than a load in every hour, so its dollars are smaller whatever the
prices. Both are given, with the window's price less every hour's, in USD per MWh and in percent. No CO2 is given (a window's tons are
flat_load_dollars_tons's, asked alone), and no real-time price.
"""

import os
import re

import pandas as pd

import q_flat_load_dollars_tons as fl
from research_common import NoData, callout, do_file, fmt, table_line

NAME = "window_against_flat"
TITLE = "A LOAD IN A DAILY WINDOW AGAINST THE SAME LOAD IN EVERY HOUR"
ASKS = ("What did a load that runs only between two clock hours each day pay for day-ahead energy, set against the same load in every hour, "
        "per MWh and in all, on ERCOT, CAISO and SPP, over a year named or the last twelve whole months?")
EXAMPLE = "What would a 100 MW load that ran only from 10 p.m. to 6 a.m. have paid for day-ahead energy in ERCOT in 2025, against a load in every hour?"
# the clock words of a window as engine.words pads them ("10 p.m." is " 10 p m "), and the words of a load in every hour beside it. Five
# groups, one more than flat_load_dollars_tons, which reads a window alone (and since this session refuses a window set against every hour)
CLOCK_WORDS = (" a m ", " p m ", " am ", " pm ", " noon ", " midnight ", " 00 ")
AGAINST = (" every hour ", " each hour ", " all hours ", " all the hours ", " flat ", "around the clock", "round-the-clock", " 24 7 ",
           " baseload ", " 24 hours a day ", " 24 hours per day ", " all day ")
MATCH = [CLOCK_WORDS, (" load", " data center ", " datacenter "), (" mw ", "megawatt"),
         ("paid", " pay", "cost", "dollar", " bill", "spend", "cheap", "price", "expensive", " dearer "), AGAINST]
AVOID = fl.AVOID
NOT_APPLIED = fl.NOT_APPLIED
PLACES = fl.PLACES
COVERS = fl.COVERS
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices"]
READS = {"iso_hub_prices_history": ["CAISO", "SPP"], "iso_dam_hub_prices": ["CAISO", "ERCOT", "SPP"]}
CSV_NAME = "erw_2026_research_window_against_flat.csv"
READINGS = ("window", "every hour")


def against(question):
    """True when the question sets its load against the same load in every hour (the words of AGAINST, as engine.words pads them)."""
    w = " " + re.sub(r"[^a-z0-9%-]+", " ", (question or "").lower()) + " "
    return any(k in w for k in AGAINST)


def compute(in_dir=None, question=None):
    window = fl._window(question)
    if window is None:
        raise NoData("the question names no daily window between two clock hours to set against every hour; " + fl.WINDOW_READS)
    if not against(question):
        raise NoData("the question names no load in every hour to set the window against; a window alone is read by flat_load_dollars_tons")
    w = fl._words(question)
    w_span = re.sub(r" hours (?:a|per|each|every) day | (?:half|part) of (?:each|the) day ", " ", w)
    span = fl.SPAN_NOT_READ.search(re.sub(r" (?:each day|every day|daily) ", " ", w_span))
    if span:
        raise NoData(f"the question names a span this answer does not read ({span.group(1)}); it reads a calendar year named, or the last twelve whole months")
    if any(k in w for k in fl.CO2_WORDS) or fl.rm.asked(question):
        raise NoData("the question asks for CO2; this answer sets the window's day-ahead dollars against every hour's and gives no tons (a window's "
                     "tons, asked alone, are read by flat_load_dollars_tons)")
    rt = re.search(r" (real time|realtime|rtm|rt|spot|15 minute|five minute|5 minute) ", " " + re.sub(r"[^a-z0-9]+", " ", (question or "").lower()) + " ")
    if rt:
        raise NoData(f"the question asks for {rt.group(1)} prices; this answer reads each grid's day-ahead hourly prices and no real-time price")
    mw, stated = fl._mw(question)
    grids = fl._grids(question)
    a, b, words = fl._period(question, in_dir, grids, ["price"])
    stamps = pd.date_range(a, b - pd.Timedelta(hours=1), freq="h")
    slots_all = pd.Index([t.strftime(fl.SLOT) for t in stamps])
    in_win = set(t.strftime(fl.SLOT) for t in stamps if t.hour in window["hours"])
    n_win = len(in_win)
    held, left = {}, []
    for g in grids:
        shift = pd.Timedelta(hours=-fl.CLOCK[g][0])      # the UTC hours of the grid's standard-time period
        price, reads, counts = fl._prices(g, in_dir, a + shift, b + shift, None)
        p = fl._in_window(price, g, list(range(24)))
        p = p[p.index.isin(slots_all)]
        got_win = int(sum(1 for s in p.index if s in in_win))
        if len(p) < fl.FLOOR * len(slots_all) or got_win < fl.FLOOR * n_win:
            left.append(f"{g} {len(p):,} of {len(slots_all):,} hours and {got_win:,} of the window's {n_win:,}")
            continue
        held[g] = (p, reads)
    if not held:
        raise NoData(f"no grid named holds a day-ahead price in at least 95 percent of the hours {words} and of the window's: " + "; ".join(left))
    joint = None
    for p, _r in held.values():
        joint = p.index if joint is None else joint.intersection(p.index)
    joint_win = [s for s in joint if s in in_win]
    if len(joint) < fl.FLOOR * len(slots_all) or len(joint_win) < fl.FLOOR * n_win:
        raise NoData(f"the grids named hold a day-ahead price together in {len(joint):,} of the {len(slots_all):,} hours {words} and "
                     f"{len(joint_win):,} of the window's {n_win:,}, under 95 percent")
    joint = sorted(joint)
    rows = []
    for g, (p, reads) in held.items():
        table = "ercot_all_hub_prices_history" if g == "ERCOT" else "iso_hub_prices_history"
        x = p.loc[joint]
        month = pd.Series([s[:7] for s in x.index], index=x.index)
        win = pd.Series([s in in_win for s in x.index], index=x.index)
        for m in sorted(set(month)):
            days = pd.Period(m, "M").days_in_month
            for reading, keep in (("window", (month == m) & win), ("every hour", month == m)):
                rows.append({"grid": g, "reading": reading, "month": m, "mw": mw, "hours": int(keep.sum()),
                             "hours_in_month": days * (len(window["hours"]) if reading == "window" else 24),
                             "sum_price": round(float(x[keep].sum()), 4), "unit": "USD per MWh summed over the hours",
                             "window_start": window["start"], "window_end": window["end"], "clock": fl.CLOCK[g][1],
                             "table": table, "read": reads.get(table) or max(reads.values())})
    load = f"a {fmt(mw, 0)} MW load running only {window['words']} each day"
    asks = (f"What did {load} ({fl._clocks_said(list(held))}) pay for day-ahead energy {words}, on {', '.join(held)}, against the same "
            f"{fmt(mw, 0)} MW in every hour?" + ("" if stated else " (No size was named: the figures are for 1 MW.)")
            + "".join(f" (A grid was named and is left out: {x}.)" for x in left))
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES if (t == "ercot_all_hub_prices_history" and "ERCOT" in held)
                             or (t != "ercot_all_hub_prices_history" and set(held) - {"ERCOT"})],
                  "asks": asks, "words": words, "window": window, "clock": fl._clocks_said(list(held)), "left": left, "stated": stated,
                  "hours_period": len(slots_all), "hours_window_period": n_win, "load": load}


def numbers(rows):
    n = {"mw": float(rows[0]["mw"]), "window_start": int(rows[0]["window_start"]), "window_end": int(rows[0]["window_end"])}
    n["window_hours_a_day"] = (n["window_end"] - n["window_start"]) % 24
    grids = []
    for r in rows:
        if r["grid"] not in grids:
            grids.append(r["grid"])
    for g in grids:
        k = g.lower()
        mean = {}
        for reading, tag in (("window", "window"), ("every hour", "all")):
            x = [r for r in rows if r["grid"] == g and r["reading"] == reading]
            s, h = sum(float(r["sum_price"]) for r in x), sum(int(r["hours"]) for r in x)
            mean[tag] = s / h
            n[f"{k}_{tag}_hours"] = h
            n[f"{k}_{tag}_usd"] = round(n["mw"] * s, 2)
            n[f"{k}_{tag}_usd_mwh"] = round(s / h, 4)
        # the difference and the percent of the unrounded means (a difference of two rounded means can be off in its fourth decimal)
        n[f"{k}_window_less_all_usd_mwh"] = round(mean["window"] - mean["all"], 4)
        n[f"{k}_window_vs_all_pct"] = round((mean["window"] / mean["all"] - 1) * 100, 2)
        n[f"{k}_window_share_of_usd_pct"] = round(n[f"{k}_window_usd"] / n[f"{k}_all_usd"] * 100, 2)
    return n


def _usd(v):
    return f"USD {fmt(v / 1e6, 1)} million" if abs(v) >= 1e6 else f"USD {fmt(v, 0)}"


def _side(n, g):
    k = g.lower()
    d = n[f"{k}_window_less_all_usd_mwh"]
    return (f"USD {fmt(abs(d), 2)} per MWh ({fmt(abs(n[k + '_window_vs_all_pct']), 1)} percent) "
            f"{'cheaper' if d < 0 else 'dearer' if d > 0 else 'neither cheaper nor dearer'} than the average hour")


def card(rows, meta, n):
    grids = []
    for r in rows:
        if r["grid"] not in grids:
            grids.append(r["grid"])
    load = meta["load"]
    w = meta["words"]
    parts = []
    for g in grids:
        k = g.lower()
        parts.append(f"on {g}, {_usd(n[k + '_window_usd'])} for the window, USD {fmt(n[k + '_window_usd_mwh'], 2)} per MWh over "
                     f"{fmt(n[k + '_window_hours'], 0)} hours, against {_usd(n[k + '_all_usd'])} in every hour, USD {fmt(n[k + '_all_usd_mwh'], 2)} "
                     f"per MWh over {fmt(n[k + '_all_hours'], 0)} hours: the window's hours were {_side(n, g)}")
    sub = (f"{w[0].upper() + w[1:]}, {load} ({meta['clock']}) would have paid, at day-ahead prices, " + "; ".join(parts))
    why = (f"The window takes {fmt(n['window_hours_a_day'], 0)} of the day's 24 hours, so its MWh and its dollars are smaller than those of the same "
           f"{fmt(n['mw'], 0)} MW in every hour whatever the prices; the price per MWh is the like figure. "
           + " ".join(f"On {g} the window paid {fmt(n[g.lower() + '_window_share_of_usd_pct'], 1)} percent of every hour's dollars." for g in grids)
           + f" Both readings are over the same hours: the window's are among every hour's, on {meta['clock']}. The price in an hour is the "
           "flat-load answers' day-ahead hub price (ERCOT's hub average; the mean of CAISO's SP15 and NP15; of SPP's North and South hubs). "
           "Energy only: no delivery charge, no capacity or ancillary charge, no CO2.")
    if len(grids) > 1:
        why += " The grids are compared over the hours every grid named holds."
    months = sorted({r["month"] for r in rows})
    series = []
    for g in grids:
        for reading in READINGS:
            vals = []
            for m in months:
                r = next(r for r in rows if r["grid"] == g and r["reading"] == reading and r["month"] == m)
                vals.append(round(float(r["sum_price"]) / int(r["hours"]), 2) if int(r["hours"]) else None)
            series.append({"name": f"{g}, {'the window' if reading == 'window' else 'every hour'}, USD/MWh", "type": "line", "unit": "USD/MWh",
                           "values": vals})
    chart = {"kind": "lines", "x": months, "x_label": "Month (each grid's standard time)", "series": series,
             "y_left_label": "Day-ahead price paid, USD per MWh", "decimals": 2}
    g = grids[0].lower()
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"USD per MWh, {grids[0]}", "every hour", f"USD {fmt(n[g + '_all_usd_mwh'], 2)}", "the window",
                                 f"USD {fmt(n[g + '_window_usd_mwh'], 2)}", "per MWh"),
                         callout(f"Day-ahead energy, {grids[0]}", "every hour", _usd(n[g + "_all_usd"]), "the window", _usd(n[g + "_window_usd"]), "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, window_against_flat). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
mw = float(d["mw"].iloc[0])
g = d.groupby(["grid", "reading"], sort=False).agg(s=("sum_price", "sum"), h=("hours", "sum"))
for grid in dict.fromkeys(d["grid"]):
    k = grid.lower()
    w, a = g.loc[(grid, "window")], g.loc[(grid, "every hour")]
    print("%%s_window_hours=%%d" %% (k, w["h"]))
    print("%%s_all_hours=%%d" %% (k, a["h"]))
    print("%%s_window_usd=%%.2f" %% (k, mw * w["s"]))
    print("%%s_all_usd=%%.2f" %% (k, mw * a["s"]))
    print("%%s_window_usd_mwh=%%.4f" %% (k, w["s"] / w["h"]))
    print("%%s_all_usd_mwh=%%.4f" %% (k, a["s"] / a["h"]))
    print("%%s_window_less_all_usd_mwh=%%.4f" %% (k, w["s"] / w["h"] - a["s"] / a["h"]))
    print("%%s_window_vs_all_pct=%%.2f" %% (k, ((w["s"] / w["h"]) / (a["s"] / a["h"]) - 1) * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, window_against_flat: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mw hours sum_price, replace force",
        "collapse (sum) s = sum_price hours (first) mw, by(grid reading)",
        "gen double usd = mw * s",
        "gen double usd_mwh = s / hours",
        "format usd %16.2f",
        "format usd_mwh %12.4f",
        "list grid reading hours usd usd_mwh, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
