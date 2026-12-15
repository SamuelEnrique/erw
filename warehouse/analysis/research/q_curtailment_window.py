"""Research answer: how much of CAISO's wind or solar curtailment fell in a daily window between two clock hours.

Chain 910 (15 December 2026, session 23071, the eighth thirty's ja02). "In 2024, how much of CAISO's solar curtailment fell between
10 a.m. and 2 p.m.?" was refused by the curtailment price and CO2 answer, which gives the 24 hours of the day and no named hour. This
answer reads the curtailment as the curtailment-hours answer reads it (q_caiso_curtailment_hours.compute, asked for the same fuel and
period: caiso_curtailment_intervals, each five-minute MW counted as MW x 5/60 MWh and each hourly MWh as it is, summed into clock hours
of Pacific standard time, UTC-8 all year; every Pacific day of the period held; a year named, a month named with its year, a year so far,
or the latest whole year), sums those hours by hour of the day, and gives the MWh that fell in the window's hours of the day against
every MWh of the period. The window is the flat-load answer's (q_flat_load_dollars_tons._window: two whole clock hours joined by "to",
"until", "through" or a hyphen, or by "and" after "between"; the hours from the first up to the second; a window whose end is not after
its start runs through midnight), read on Pacific standard time: from March to November the wall clock reads an hour later.

No price, CO2 rate or load is read (the curtailment price and CO2 answer gives those for the hours with curtailment), and no threshold
(the curtailment-hours answer counts the hours above one). CAISO publishes one curtailment figure for its whole system: the window's share
says nothing of where on the grid the energy was curtailed.
"""

import os

import q_caiso_curtailment_hours as hours_answer
import q_flat_load_dollars_tons as fl
from research_common import NoData, callout, do_file, fmt, table_line

NAME = "curtailment_window"
TITLE = "THE SHARE OF CAISO'S CURTAILMENT IN A DAILY WINDOW"
ASKS = ("How much of CAISO's wind or solar curtailment, in MWh, fell in a daily window between two clock hours (Pacific standard time), "
        "against every MWh it curtailed, over a year named, a month named with its year, a year so far or the latest whole year?")
EXAMPLE = "In 2024, how much of CAISO's solar curtailment fell between 10 a.m. and 2 p.m.?"
CLOCK_WORDS = (" a m ", " p m ", " am ", " pm ", " noon ", " midnight ", " 00 ")
# six groups: one more than the curtailment price and CO2 answer, which holds "curtail" twice, the grid, the hours and its measures (the
# clock words are among them since session 23041); that answer still takes a window asked with a price, a CO2 rate or a load (AVOID below),
# and refuses its clock hours by name
MATCH = [("curtail",), ("caiso", "california"), CLOCK_WORDS, ("curtail",), (" between ", " from ", " to ", " until ", " through "),
         ("how much", "how many", "share", "percent", "fraction", "proportion", "what part", " mwh ", " gwh ")]
AVOID = ("price", " cost", "paid", " pay", "dollar", " usd ", "co2", "carbon", "emission", " tons", "tonnes", " clean", " dirt", " load",
         "data center", "datacenter", "batter", "forecast", " spp ", "southwest power pool", "ercot", "texas")
PLACES = {"caiso", "california"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["caiso_curtailment_intervals"]
CSV_NAME = "erw_2026_research_curtailment_window.csv"
ZONE = "Pacific standard time (UTC-8 all year)"


def _clock(h):
    return f"{h % 24:02d}:00"


def compute(in_dir=None, question=None):
    window = fl._window(question)
    if window is None:
        raise NoData("the question names no daily window between two clock hours; " + fl.WINDOW_READS)
    # the curtailment-hours answer is asked the question without its clock hours, so that its fuel, period and refusals are its own
    rest = fl._CLOCK.sub(" ", question or "")
    _fuels, thr, _per = hours_answer.read_question(rest)
    if thr:
        raise NoData(f"the question names a threshold ({thr['words']}); this answer sums every MWh curtailed in the window's hours, and the hours "
                     "above a threshold are counted by the curtailment-hours answer, asked without a window")
    got, meta = hours_answer.compute(in_dir, rest)
    days = int(got[0]["hours_in_period"]) // 24
    both = "solar_mwh" in got[0]
    by = {k: {"hours": 0, "mwh": 0.0, "solar": 0.0, "wind": 0.0, "read": ""} for k in range(24)}
    for r in got:
        b = by[int(r["hour_pst"][11:13])]
        b["hours"] += 1
        b["mwh"] += float(r["mwh"])
        if both:
            b["solar"] += float(r["solar_mwh"])
            b["wind"] += float(r["wind_mwh"])
        b["read"] = max(b["read"], r["read"])
    rows = []
    for k in range(24):
        b = by[k]
        row = {"hour_of_day": k, "clock": _clock(k), "in_window": int(k in window["hours"]), "hours_with_curtailment": b["hours"],
               "mwh": round(b["mwh"], 6)}
        if both:
            row.update({"solar_mwh": round(b["solar"], 6), "wind_mwh": round(b["wind"], 6)})
        row.update({"days_in_period": days, "period": meta["label"], "fuel": meta["what"], "window": f"{_clock(window['start'])} to {_clock(window['end'])}",
                    "zone": ZONE, "table": TABLES[0], "read": b["read"]})
        rows.append(row)
    asks = (f"How many MWh of CAISO's {meta['what']} curtailment in {meta['label']} fell {window['words']} each day ({ZONE}), and what share of every "
            f"MWh it curtailed in the period was that? ({meta['said']})")
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "asks": asks, "what": meta["what"], "label": meta["label"], "said": meta["said"],
                  "window": window}


def numbers(rows):
    inside = [r for r in rows if int(r["in_window"])]
    all_mwh = sum(float(r["mwh"]) for r in rows)
    win_mwh = sum(float(r["mwh"]) for r in inside)
    if all_mwh <= 0:
        raise NoData("no MWh was curtailed in the period: there is no share to give")
    days = int(rows[0]["days_in_period"])
    top = max(rows, key=lambda r: (float(r["mwh"]), -int(r["hour_of_day"])))
    n = {"window_mwh": round(win_mwh, 6), "all_mwh": round(all_mwh, 6), "outside_mwh": round(all_mwh - win_mwh, 6),
         "window_share_pct": round(win_mwh / all_mwh * 100, 4), "window_hours_a_day": len(inside),
         "window_share_of_day_pct": round(len(inside) / 24 * 100, 4), "days_in_period": days,
         "window_hours_in_period": len(inside) * days,
         "window_hours_with_curtailment": sum(int(r["hours_with_curtailment"]) for r in inside),
         "hours_with_curtailment": sum(int(r["hours_with_curtailment"]) for r in rows),
         "top_hour_of_day": int(top["hour_of_day"]), "top_hour_of_day_mwh": float(top["mwh"])}
    if "solar_mwh" in rows[0]:
        n["window_solar_mwh"] = round(sum(float(r["solar_mwh"]) for r in inside), 6)
        n["window_wind_mwh"] = round(sum(float(r["wind_mwh"]) for r in inside), 6)
    return n


def card(rows, meta, n):
    what, label, w = meta["what"], meta["label"], meta["window"]
    span = f"from {_clock(w['start'])} to {_clock(w['end'])}"
    sub = (f"In {label}, {fmt(n['window_mwh'], 0)} MWh of CAISO's {what} curtailment fell {span} Pacific standard time, "
           f"{fmt(n['window_share_pct'], 1)}% of the {fmt(n['all_mwh'], 0)} MWh it curtailed, in {fmt(n['window_hours_a_day'], 0)} of the day's 24 hours "
           f"({fmt(n['window_share_of_day_pct'], 1)}% of the day); CAISO curtailed {what} in {fmt(n['window_hours_with_curtailment'], 0)} of the "
           f"window's {fmt(n['window_hours_in_period'], 0)} hours")
    split = (f" Of the window's MWh, solar {fmt(n['window_solar_mwh'], 0)} and wind {fmt(n['window_wind_mwh'], 0)}." if "window_solar_mwh" in n else "")
    why = (f"CAISO's own curtailment record as the warehouse holds it (caiso_curtailment_intervals), {label} ({meta['said']}), read as the "
           "curtailment-hours answer reads it: each five-minute MW counted as MW x 5/60 MWh and each hourly MWh as it is, summed into clock hours of "
           f"Pacific standard time, UTC-8 all year, every Pacific day of the period held. Those hours are summed by hour of the day; the window is the "
           f"hours of the day {span}, the hour from {_clock(w['end'])} not in it. From March to November the wall clock reads an hour later: on "
           f"daylight saving time the window is {_clock(w['start'] + 1)} to {_clock(w['end'] + 1)}.{split} The hour of the day with the most "
           f"curtailment was the hour from {_clock(n['top_hour_of_day'])}, {fmt(n['top_hour_of_day_mwh'], 0)} MWh. Every reason is counted together "
           "(local congestion and system oversupply). Left out: where on the grid a curtailment was (CAISO publishes one figure for its whole "
           "system), what the energy was worth, and the price or the CO2 rate of those hours (asked without a window, the curtailment price and "
           "CO2 answer gives them).")
    chart = {"kind": "bars_free", "x": [r["clock"] for r in rows], "x_label": "Hour of the day, Pacific standard time (UTC-8 all year)",
             "series": [{"name": f"{what.capitalize()} curtailed in the window, MWh", "type": "bar", "unit": "MWh",
                         "values": [round(float(r["mwh"]), 1) if int(r["in_window"]) else 0 for r in rows]},
                        {"name": f"{what.capitalize()} curtailed in the other hours, MWh", "type": "bar", "unit": "MWh",
                         "values": [0 if int(r["in_window"]) else round(float(r["mwh"]), 1) for r in rows]}],
             "y_left_label": "MWh curtailed in the period", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"CAISO, {what} curtailed, {label}", "in all", f"{fmt(n['all_mwh'], 0)} MWh", f"{span}",
                                 f"{fmt(n['window_mwh'], 0)} MWh", ""),
                         callout("Share in the window", "of the day's hours", f"{fmt(n['window_share_of_day_pct'], 1)}%", "of the MWh",
                                 f"{fmt(n['window_share_pct'], 1)}%", "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_window). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
w = d[d["in_window"] == 1]
days = int(d["days_in_period"].iloc[0])
print("window_mwh=%%.6f" %% w["mwh"].sum())
print("all_mwh=%%.6f" %% d["mwh"].sum())
print("outside_mwh=%%.6f" %% (d["mwh"].sum() - w["mwh"].sum()))
print("window_share_pct=%%.4f" %% (w["mwh"].sum() / d["mwh"].sum() * 100))
print("window_hours_a_day=%%d" %% len(w))
print("window_share_of_day_pct=%%.4f" %% (len(w) / 24 * 100))
print("days_in_period=%%d" %% days)
print("window_hours_in_period=%%d" %% (len(w) * days))
print("window_hours_with_curtailment=%%d" %% w["hours_with_curtailment"].sum())
print("hours_with_curtailment=%%d" %% d["hours_with_curtailment"].sum())
if "solar_mwh" in d.columns:
    print("window_solar_mwh=%%.6f" %% w["solar_mwh"].sum())
    print("window_wind_mwh=%%.6f" %% w["wind_mwh"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_window: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring hour_of_day in_window hours_with_curtailment mwh days_in_period, replace force",
        "egen double all_mwh = total(mwh)",
        "egen double window_mwh = total(mwh * in_window)",
        "gen double window_share_pct = window_mwh / all_mwh * 100",
        "egen window_hours_with_curtailment = total(hours_with_curtailment * in_window)",
        "format all_mwh window_mwh %16.6f",
        "format window_share_pct %12.4f",
        "list window_mwh all_mwh window_share_pct window_hours_with_curtailment in 1, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
