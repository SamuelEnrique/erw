"""Research answer: the hour of the day in which CAISO's wind or solar curtailment was largest over a period.

Chain 910 (15 December 2026, session 23094, the eleventh thirty's ma02). "On a typical day of 2024, when did CAISO's solar curtailment
peak, and how many MWh fell in that hour across the year?" was given the year's total MWh by the yearly curtailment answer, which names no
hour. This answer reads the curtailment as the curtailment-hours answer reads it (q_caiso_curtailment_hours.compute, asked for the same
fuel and period: caiso_curtailment_intervals, each five-minute MW counted as MW x 5/60 MWh and each hourly MWh as it is, summed into clock
hours of Pacific standard time, UTC-8 all year; every Pacific day of the period held; a year named, a month named with its year, a year so
far, or the latest whole year), sums those hours by hour of the day, as the daily-window answer does (q_curtailment_window), and names the
hour of the day with the most MWh over the period, its MWh, and its share of every MWh curtailed. Of two hours level, the earlier is named
and the tie is counted. From March to November the wall clock reads an hour later than Pacific standard time; the card says both.

No price, CO2 rate or load is read, and no threshold. CAISO publishes one curtailment figure for its whole system.
"""

import os
import re

import q_caiso_curtailment_hours as hours_answer
from research_common import NoData, callout, do_file, fmt, table_line

NAME = "curtailment_peak_hour"
TITLE = "THE HOUR OF THE DAY WHEN CAISO CURTAILED MOST"
ASKS = ("In which hour of the day (Pacific standard time) did CAISO curtail the most wind or solar, in MWh summed over a year named, a month "
        "named with its year, a year so far or the latest whole year, and what share of every MWh it curtailed was that hour?")
EXAMPLE = "On a typical day of 2024, when did CAISO's solar curtailment peak, and how many MWh fell in that hour across the year?"
# the words that ask for an hour of the day (not a clock hour named: a window between two clock hours is q_curtailment_window's)
DAY_HOUR_WORDS = ("which hour ", "what hour ", "hour of the day", "hour of day", "typical day", "average day", "time of day",
                  "time of the day", "at what time", "what time of")
# the hours of the day in the plural (the fourth thirty's fa03, the sixth's ha02) stay with the curtailment price and CO2 answer, which
# leads with the three hours of the day with the most MWh
PLURAL_HOURS = ("which hours", "what hours", "hours of the day", "hours of day")
HIGH_WORDS = ("peak", "most", "largest", "highest", "biggest", "greatest", "heaviest", " top ")
LOW_WORDS = (" least ", " lowest ", " fewest ", " smallest ")
# Six groups, "curtail" written twice, as the daily-window answer's (the two never meet: a clock hour is in this one's AVOID). The curtailment
# price and CO2 answer holds five, with "hour of the day" among its measure words, and took "which hour of the day saw the most solar
# curtailment" with its three hours and a price; asked with a price, a cost or a CO2 rate, a question still goes there (AVOID below)
MATCH = [("curtail",), ("caiso", "california"), DAY_HOUR_WORDS, HIGH_WORDS + LOW_WORDS, ("curtail",), ("curtail",)]
AVOID = ("price", " cost", "paid", " pay", "dollar", " usd ", "co2", "carbon", "emission", " tons", "tonnes", " clean", " dirt", " load",
         "data center", "datacenter", "batter", "forecast", " spp ", "southwest power pool", "ercot", "texas", "cheaper", "dearer", "expensive",
         " a m ", " p m ", " am ", " pm ", " noon ", " midnight ") + PLURAL_HOURS
PLACES = {"caiso", "california"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["caiso_curtailment_intervals"]
CSV_NAME = "erw_2026_research_curtailment_peak_hour.csv"
ZONE = "Pacific standard time (UTC-8 all year)"
# the words of a typical or an average day are this answer's own, and are taken out before the hours answer reads the question (its
# refusals of "a day", "daily" and "per day" are for a run of hours or hours a day, which this question does not ask)
OWN_DAY_WORDS = re.compile(r"\b(?:on |in |for |over )?(?:an? |the )?(?:typical|average|ordinary|normal) day\b|\bof the day\b|\bof day\b", re.I)


def _clock(h):
    return f"{h % 24:02d}:00"


def compute(in_dir=None, question=None):
    rest = OWN_DAY_WORDS.sub(" ", question or "")
    _fuels, thr, _per = hours_answer.read_question(rest)
    if thr:
        raise NoData(f"the question names a threshold ({thr['words']}); this answer sums every MWh curtailed in each hour of the day, and the "
                     "hours above a threshold are counted by the curtailment-hours answer")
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
        row = {"hour_of_day": k, "clock": _clock(k), "hours_with_curtailment": b["hours"], "mwh": round(b["mwh"], 6)}
        if both:
            row.update({"solar_mwh": round(b["solar"], 6), "wind_mwh": round(b["wind"], 6)})
        row.update({"days_in_period": days, "period": meta["label"], "fuel": meta["what"], "zone": ZONE, "table": TABLES[0],
                    "read": b["read"] or max(x["read"] for x in by.values())})
        rows.append(row)
    w = " " + re.sub(r"[^a-z0-9%-]+", " ", (question or "").lower()) + " "      # the words as engine.pick matched them
    lead = "min" if any(k in w for k in LOW_WORDS) and not any(k in w for k in HIGH_WORDS) else "max"
    asks = (f"In which hour of the day ({ZONE}) did CAISO curtail the {'least' if lead == 'min' else 'most'} {meta['what']} in {meta['label']}, "
            f"summed over the period, how many MWh was that, and what share of every MWh it curtailed? ({meta['said']})")
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "asks": asks, "what": meta["what"], "label": meta["label"], "said": meta["said"],
                  "lead": lead}


def numbers(rows):
    all_mwh = sum(float(r["mwh"]) for r in rows)
    if all_mwh <= 0:
        raise NoData("no MWh was curtailed in the period: there is no hour of the day to name")
    top_v = max(round(float(r["mwh"]), 6) for r in rows)
    tied = [r for r in rows if round(float(r["mwh"]), 6) == top_v]
    top = min(tied, key=lambda r: int(r["hour_of_day"]))
    days = int(rows[0]["days_in_period"])
    n = {"all_mwh": round(all_mwh, 6), "top_hour_of_day": int(top["hour_of_day"]), "top_hour_mwh": round(float(top["mwh"]), 6),
         "top_hour_share_pct": round(float(top["mwh"]) / all_mwh * 100, 4), "top_hour_mwh_per_day": round(float(top["mwh"]) / days, 6),
         "top_hour_hours_with_curtailment": int(top["hours_with_curtailment"]), "days_in_period": days, "hours_tied_at_top": len(tied),
         "hours_with_curtailment": sum(int(r["hours_with_curtailment"]) for r in rows)}
    if "solar_mwh" in rows[0]:
        n["top_hour_solar_mwh"] = round(float(top["solar_mwh"]), 6)
        n["top_hour_wind_mwh"] = round(float(top["wind_mwh"]), 6)
    # the hour with the fewest MWh, the earliest of those level (asked for the least, it leads)
    low_v = min(round(float(r["mwh"]), 6) for r in rows)
    low_tied = [r for r in rows if round(float(r["mwh"]), 6) == low_v]
    low = min(low_tied, key=lambda r: int(r["hour_of_day"]))
    n.update({"bottom_hour_of_day": int(low["hour_of_day"]), "bottom_hour_mwh": round(float(low["mwh"]), 6),
              "bottom_hour_share_pct": round(float(low["mwh"]) / all_mwh * 100, 4), "hours_tied_at_bottom": len(low_tied)})
    return n


def card(rows, meta, n):
    what, label = meta["what"], meta["label"]
    h = n["top_hour_of_day"]
    span = f"from {_clock(h)} to {_clock(h + 1)}"
    tie = f" (the earliest of {n['hours_tied_at_top']} hours level)" if n["hours_tied_at_top"] > 1 else ""
    sub = (f"In {label}, CAISO curtailed the most {what} in the hour of the day {span} Pacific standard time ({_clock(h + 1)} to "
           f"{_clock(h + 2)} on daylight saving time){tie}: {fmt(n['top_hour_mwh'], 0)} MWh over the period's {fmt(n['days_in_period'], 0)} days, "
           f"{fmt(n['top_hour_share_pct'], 1)}% of the {fmt(n['all_mwh'], 0)} MWh it curtailed")
    if meta.get("lead") == "min":      # the least asked: the hour with the fewest MWh leads, the most follows
        b = n["bottom_hour_of_day"]
        btie = f" (the earliest of {n['hours_tied_at_bottom']} hours level)" if n["hours_tied_at_bottom"] > 1 else ""
        sub = (f"In {label}, CAISO curtailed the least {what} in the hour of the day from {_clock(b)} to {_clock(b + 1)} Pacific standard time"
               f"{btie}: {fmt(n['bottom_hour_mwh'], 0)} MWh over the period's {fmt(n['days_in_period'], 0)} days; the most, "
               f"{fmt(n['top_hour_mwh'], 0)} MWh, in the hour {span}{tie}")
    split = (f" Of that hour's MWh, solar {fmt(n['top_hour_solar_mwh'], 0)} and wind {fmt(n['top_hour_wind_mwh'], 0)}."
             if "top_hour_solar_mwh" in n else "")
    why = (f"CAISO's own curtailment record as the warehouse holds it (caiso_curtailment_intervals), {label} ({meta['said']}), read as the "
           "curtailment-hours answer reads it: each five-minute MW counted as MW x 5/60 MWh and each hourly MWh as it is, summed into clock hours of "
           "Pacific standard time, UTC-8 all year, every Pacific day of the period held. Those hours are summed by hour of the day, and the hour "
           f"with the most MWh is named; of two hours level the earlier is. On an average day of the period that hour held "
           f"{fmt(n['top_hour_mwh_per_day'], 0)} MWh, and CAISO curtailed {what} in it on {fmt(n['top_hour_hours_with_curtailment'], 0)} of the "
           f"{fmt(n['days_in_period'], 0)} days.{split} From March to November the wall clock reads an hour later than Pacific standard time. "
           "Every reason is counted together (local congestion and system oversupply). Left out: where on the grid a curtailment was (CAISO "
           "publishes one figure for its whole system), what the energy was worth, and the price or CO2 rate of those hours (the curtailment price "
           "and CO2 answer gives them).")
    chart = {"kind": "bars_free", "x": [r["clock"] for r in rows], "x_label": "Hour of the day, Pacific standard time (UTC-8 all year)",
             "series": [{"name": f"{what.capitalize()} curtailed in the hour, summed over the period, MWh", "type": "bar", "unit": "MWh",
                         "values": [round(float(r["mwh"]), 1) for r in rows]}],
             "y_left_label": "MWh curtailed in the period", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"CAISO, {what} curtailed, {label}", "in all", f"{fmt(n['all_mwh'], 0)} MWh", f"{span} PST",
                                 f"{fmt(n['top_hour_mwh'], 0)} MWh", ""),
                         callout("That hour's share", "of the MWh", f"{fmt(n['top_hour_share_pct'], 1)}%", "on an average day",
                                 f"{fmt(n['top_hour_mwh_per_day'], 0)} MWh", "")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_peak_hour). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
days = int(d["days_in_period"].iloc[0])
top = d[d["mwh"].round(6) == d["mwh"].round(6).max()].sort_values("hour_of_day")
t = top.iloc[0]
print("all_mwh=%%.6f" %% d["mwh"].sum())
print("top_hour_of_day=%%d" %% t["hour_of_day"])
print("top_hour_mwh=%%.6f" %% t["mwh"])
print("top_hour_share_pct=%%.4f" %% (t["mwh"] / d["mwh"].sum() * 100))
print("top_hour_mwh_per_day=%%.6f" %% (t["mwh"] / days))
print("top_hour_hours_with_curtailment=%%d" %% t["hours_with_curtailment"])
print("days_in_period=%%d" %% days)
print("hours_tied_at_top=%%d" %% len(top))
print("hours_with_curtailment=%%d" %% d["hours_with_curtailment"].sum())
if "solar_mwh" in d.columns:
    print("top_hour_solar_mwh=%%.6f" %% t["solar_mwh"])
    print("top_hour_wind_mwh=%%.6f" %% t["wind_mwh"])
low = d[d["mwh"].round(6) == d["mwh"].round(6).min()].sort_values("hour_of_day")
b = low.iloc[0]
print("bottom_hour_of_day=%%d" %% b["hour_of_day"])
print("bottom_hour_mwh=%%.6f" %% b["mwh"])
print("bottom_hour_share_pct=%%.4f" %% (b["mwh"] / d["mwh"].sum() * 100))
print("hours_tied_at_bottom=%%d" %% len(low))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_peak_hour: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring hour_of_day hours_with_curtailment mwh days_in_period, replace force",
        "egen double all_mwh = total(mwh)",
        "egen double top_hour_mwh = max(mwh)",
        "gen double top_hour_share_pct = top_hour_mwh / all_mwh * 100",
        "gen double top_hour_mwh_per_day = top_hour_mwh / days_in_period",
        "format all_mwh top_hour_mwh top_hour_mwh_per_day %16.6f",
        "format top_hour_share_pct %12.4f",
        "list hour_of_day mwh if mwh == top_hour_mwh, noobs",
        "list all_mwh top_hour_mwh top_hour_share_pct top_hour_mwh_per_day in 1, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
