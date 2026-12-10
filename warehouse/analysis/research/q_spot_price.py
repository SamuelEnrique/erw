"""Research answer: the spot price of WTI crude, Brent crude or Henry Hub natural gas on the latest trading day held.

Chain 840 (part D2, the twenty's o07; the sixty's d12 had been answered by the planner from the same table). EIA's spot
prices, as the warehouse holds them (eia_fuel_spot_prices): WTI at Cushing (RWTC) and Brent (RBRTE) in USD per barrel,
Henry Hub natural gas (RNGWHHD) in USD per MMBtu, each trading day. The question names the price (WTI when it names
crude without Brent). The latest trading day held is set against the trading day a year before (the latest held on or
before the same date a year earlier) and against the mean of the trading days of the last 30 days held. A day EIA lists
without a value is not in the table and is not filled.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "spot_price_day"
TITLE = "THE SPOT PRICE, THE LATEST DAY HELD"
ASKS = "What was the spot price of WTI crude, Brent crude or Henry Hub natural gas on the latest trading day held, against a year before?"
MATCH = [("wti", "brent", "henry hub", "crude", "natural gas"), ("spot",)]
AVOID = ("forecast", "future", "storage", "stock", "import", "export")
PLACES = set()
COVERS = {"price", "cost"}
TAKES_QUESTION = True
TABLES = ["eia_fuel_spot_prices"]
WHICH = {"eia:wti_cushing": ("WTI crude at Cushing", "USD per barrel", "RWTC"), "eia:brent": ("Brent crude", "USD per barrel", "RBRTE"),
         "eia:henry_hub": ("Henry Hub natural gas", "USD per MMBtu", "RNGWHHD")}
CSV_NAME = "erw_2026_research_spot_price_day.csv"


def which(question):
    q = (question or "").lower()
    named = [e for e, words in (("eia:brent", ("brent",)), ("eia:wti_cushing", ("wti", "west texas")), ("eia:henry_hub", ("henry hub", "natural gas")))
             if any(w in q for w in words)]
    if len(named) > 1:
        raise NoData("the question names more than one spot price; this answer reads one")
    return named[0] if named else "eia:wti_cushing"


def compute(in_dir=None, question=None):
    ent = which(question)
    d = read_table("eia_fuel_spot_prices", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "spot_price"))
    if d.empty:
        raise NoData(f"no rows of {WHICH[ent][0]}")
    d["day"] = d["ts_utc"].str[:10]
    d = d.sort_values("day")
    last = d["day"].iloc[-1]
    t = pd.Timestamp(last)
    before = d[d["day"] <= (t - pd.DateOffset(years=1)).strftime("%Y-%m-%d")]
    if before.empty:
        raise NoData(f"no trading day of {WHICH[ent][0]} a year before {last} is held")
    month = d[d["day"] > (t - pd.Timedelta(days=30)).strftime("%Y-%m-%d")]
    rows = [{"role": "latest", "day": last, "usd": float(d["value"].iloc[-1]), "table": TABLES[0], "read": d["retrieved_at"].iloc[-1]},
            {"role": "year_before", "day": before["day"].iloc[-1], "usd": float(before["value"].iloc[-1]), "table": TABLES[0],
             "read": before["retrieved_at"].iloc[-1]}]
    rows += [{"role": "last_30_days", "day": r["day"], "usd": float(r["value"]), "table": TABLES[0], "read": r["retrieved_at"]} for _, r in month.iterrows()]
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "entity": ent,
                  "asks": f"What was the spot price of {WHICH[ent][0]} on the latest trading day held, against a year before?"}


def numbers(rows):
    a = next(r for r in rows if r["role"] == "latest")
    b = next(r for r in rows if r["role"] == "year_before")
    m = [r["usd"] for r in rows if r["role"] == "last_30_days"]
    return {"latest_day": a["day"], "latest_usd": a["usd"], "year_before_day": b["day"], "year_before_usd": b["usd"],
            "change_usd": round(a["usd"] - b["usd"], 3), "change_pct": round((a["usd"] - b["usd"]) / b["usd"] * 100, 2) if b["usd"] else None,
            "days_30": len(m), "mean_30_usd": round(sum(m) / len(m), 3)}


def card(rows, meta, n):
    name, unit, sid = WHICH[meta["entity"]]
    way = "up" if n["change_usd"] > 0 else "down" if n["change_usd"] < 0 else "unchanged"
    sub = (f"{name} was USD {fmt(n['latest_usd'], 2)} {unit[4:]} on {n['latest_day']}, {way} {fmt(abs(n['change_pct']), 1)}% from USD "
           f"{fmt(n['year_before_usd'], 2)} on {n['year_before_day']}; its mean over the {n['days_30']} trading days of the last 30 days held was "
           f"USD {fmt(n['mean_30_usd'], 2)}")
    why = (f"EIA's daily spot price, series {sid}, {unit}, as the warehouse holds it. The day a year before is the latest trading day held on or "
           "before the same date a year earlier. Days without a published value are not in the table and are not filled.")
    ch = sorted([r for r in rows if r["role"] == "last_30_days"], key=lambda r: r["day"])
    chart = {"kind": "bars_free", "x": [r["day"] for r in ch][::-1][::2][::-1], "x_label": "Trading day, the last 30 days held (every second)",
             "series": [{"name": f"{name}, {unit}", "type": "line", "unit": unit, "values": [r["usd"] for r in ch][::-1][::2][::-1]}],
             "y_left_label": unit, "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(name, n["year_before_day"], f"USD {fmt(n['year_before_usd'], 2)}", n["latest_day"], f"USD {fmt(n['latest_usd'], 2)}", unit[4:])]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, spot_price_day). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
a = d.loc[d["role"] == "latest", "usd"].iloc[0]
b = d.loc[d["role"] == "year_before", "usd"].iloc[0]
print("latest_usd=%%.3f" %% a)
print("year_before_usd=%%.3f" %% b)
print("change_pct=%%.2f" %% ((a - b) / b * 100))
print("mean_30_usd=%%.3f" %% d.loc[d["role"] == "last_30_days", "usd"].mean())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, spot_price_day: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd, replace force",
        'summarize usd if role == "latest"',
        "scalar a = r(mean)",
        'summarize usd if role == "year_before"',
        "scalar b = r(mean)",
        'summarize usd if role == "last_30_days"',
        'display "latest_usd=" %12.3f a',
        'display "change_pct=" %9.2f (a - b) / b * 100',
        'display "mean_30_usd=" %12.3f r(mean)',
    ])


SOURCE_PATH = os.path.abspath(__file__)
