"""Research answer: CAISO's curtailed wind and solar valued at the day-ahead price of each hour it was curtailed.

Chain 910 (session 23109, the twelfth thirty's nd02, an early-stage investor's "How much wind and solar did CAISO curtail in 2025, and what
was that energy worth at the day-ahead price in the hours it was curtailed?", refused by name by the curtailment-hours price answer, which
gives the price of those hours and no value of the energy). Two series, each read by the answer that already reads it: the curtailed MWh
of each clock hour of Pacific standard time (UTC-8 all year) by the curtailment-hours answer (q_caiso_curtailment_hours.compute: the
period's every Pacific day held, five-minute MW times 5/60, hourly MWh as they are), and CAISO's day-ahead hourly price by the flat-load
answer (q_flat_load_dollars_tons: the plain mean of SP15 and NP15, iso_hub_prices_history first and iso_dam_hub_prices where the history
lacks the hour; one hub alone when the question names it). The value is the sum over the curtailment hours of the hour's MWh times the
hour's price; an hour with a price below zero counts below zero in that sum, and the MWh curtailed in such hours are given beside it. The
hours lacking a price are counted and left out; the answer is refused when they hold more than 1 percent of the MWh. This is a value at
the hub's day-ahead price, not what the plants lost or were paid: CAISO publishes one figure for its whole system, not where on the grid a
curtailment was, and much curtailment is economic, offered at or below zero. Day-ahead only; a threshold, a real-time price, or a grid
other than CAISO is refused by name.
"""

import datetime as dt
import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, table_line

NAME = "curtailment_value"
TITLE = "CAISO'S CURTAILED WIND AND SOLAR, VALUED AT THE DAY-AHEAD PRICE"
ASKS = ("What was the wind and solar CAISO curtailed in a year or a month worth at the day-ahead price of each hour it was curtailed (the "
        "plain mean of SP15 and NP15)?")
EXAMPLE = "What was the wind and solar CAISO curtailed in 2025 worth at the day-ahead price of the hours it was curtailed?"
WORTH = ("worth", "value of", "valued", "dollar value", "in dollars", "how many dollars")
# "curtail" twice, as the curtailment-hours price answer does: four groups, so that a hub price answer (three) does not take a worth asked of
# curtailed energy because the question also names the day-ahead price
# SPP and ERCOT are taken so that they are refused by name: SPP's curtailment is held by day, ERCOT's not at all
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool", "ercot", "texas"), WORTH, ("curtail",)]
AVOID = ("forecast", "batter", "storage", "retail", "lost revenue", "compensat", "paid to", "carbon", "co2", "emission")
PLACES = {"caiso", "california", "sp15", "np15", "spp", "southwest power pool", "ercot", "texas"}
COVERS = {"price", "cost", "curtailment"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["caiso_curtailment_intervals", "iso_hub_prices_history", "iso_dam_hub_prices"]
READS = {"iso_hub_prices_history": ["CAISO"], "iso_dam_hub_prices": ["CAISO"]}      # CAISO's rows alone, as the flat-load answer reads them
HUB_NAMED = {" sp15 ": ("TH_SP15_GEN-APND", "SP15"), " np15 ": ("TH_NP15_GEN-APND", "NP15")}
LACK_MAX = 0.01      # the share of the curtailed MWh that may lie in hours lacking a price
CSV_NAME = "erw_2026_research_curtailment_value.csv"


MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]


def _hours_question(question):
    """The curtailment-hours answer's own question for the fuels and the period the question names, and nothing else: that answer refuses
    a question asking more than its count, and its reading of fuels and periods is the one used here."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (question or "").lower())) + " "
    solar, wind = " solar " in q or "photovoltaic" in q, " wind " in q
    fuels = "solar" if solar and not wind else "wind" if wind and not solar else "wind and solar"
    mon = "|".join(MONTHS)
    parts = re.findall(rf"\b(?:{mon}) (?:19|20)\d\d\b", q) + [y for y in re.findall(r"\b(?:19|20)\d\d\b", re.sub(rf"\b(?:{mon}) (?:19|20)\d\d\b", " ", q))]
    bare = [x for x in re.findall(rf"\b({mon})\b(?! (?:19|20)\d\d)", q) if x != "may"]
    period = " and ".join(parts + bare)
    if re.search(r"\b(?:so far|to date|year to date|ytd|this year)\b", q):
        period = (period + " so far").strip()
    return f"In how many hours{' of ' + period if period else ''} did CAISO curtail {fuels}?"


def compute(in_dir=None, question=None):
    import q_caiso_curtailment_hours as ch
    import q_flat_load_dollars_tons as fh
    w = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (question or "").lower())) + " "
    if re.search(r" spp | southwest power pool ", w):
        raise NoData("SPP's curtailment is held by day, not by hour, so it cannot be set against each hour's price; this answer values CAISO's")
    if re.search(r" ercot | texas ", w):
        raise NoData("the warehouse holds no curtailment record for ERCOT; this answer values CAISO's")
    if re.search(r" real ?time | rtm | realtime ", w):
        raise NoData("the question asks for the real-time price; this answer values the curtailed energy at the day-ahead price only")
    hubs = [v for k, v in HUB_NAMED.items() if k in w]
    if len(hubs) > 1:
        raise NoData("the question names SP15 and NP15; this answer values the energy at the plain mean of the two, or at one hub named")
    if re.search(r" (?:more than|above|over|at least|greater than|in excess of) \d", w):
        raise NoData("the question names a threshold; this answer values every hour CAISO curtailed, not the hours above a level")
    rows_h, mh = ch.compute(in_dir, _hours_question(question))
    a = pd.Timestamp(mh["start"]) + pd.Timedelta(hours=8)
    b = pd.Timestamp(mh["end"]) + pd.Timedelta(hours=8)
    if hubs:
        node, hub_word = hubs[0]
        d = fh._hub_rows("CAISO", "caiso_dam", node, in_dir, a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ"))
        price = d.set_index("ts_utc")["value"].astype(float)
        price = price[~price.index.duplicated(keep="first")]
        where = f"CAISO's {hub_word} hub"
    else:
        price, _, _ = fh._prices("CAISO", in_dir, a, b)
        where = "the plain mean of CAISO's SP15 and NP15 hubs"
    rows, lack_mwh, lack_h = [], 0.0, 0
    for r in rows_h:
        p = price.get(r["hour_utc"])
        if p is None or pd.isna(p):
            lack_mwh += float(r["mwh"])
            lack_h += 1
            continue
        rows.append({"hour_pst": r["hour_pst"], "hour_utc": r["hour_utc"], "fuel": r["fuel"], "mwh": float(r["mwh"]), "price_usd_mwh": float(p),
                     "value_usd": round(float(r["mwh"]) * float(p), 6), "table": "caiso_curtailment_intervals; iso_hub_prices_history",
                     "read": r["read"]})
    total = sum(float(r["mwh"]) for r in rows_h)
    if total and lack_mwh / total > LACK_MAX:
        raise NoData(f"{lack_h:,} curtailment hours of {mh['label']} lack a day-ahead price at {where}, holding {fmt(lack_mwh, 0)} of the "
                     f"{fmt(total, 0)} MWh curtailed, over the 1 percent this answer leaves out")
    if not rows:
        raise NoData(f"no curtailment hour of {mh['label']} holds a day-ahead price at {where}")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "what": mh["what"], "label": mh["label"], "where": where,
                  "lack_hours": lack_h, "lack_mwh": round(lack_mwh, 6), "all_mwh": round(total, 6),
                  "asks": f"What was the {mh['what']} CAISO curtailed in {mh['label']} worth at the day-ahead price of each hour it was curtailed?"}


def numbers(rows):
    mwh = sum(r["mwh"] for r in rows)
    val = sum(r["mwh"] * r["price_usd_mwh"] for r in rows)
    neg = [r for r in rows if r["price_usd_mwh"] < 0]
    return {"hours": len(rows), "mwh": round(mwh, 6), "value_usd": round(val, 6), "value_per_mwh": round(val / mwh, 6),
            "hours_below_zero": len(neg), "mwh_below_zero": round(sum(r["mwh"] for r in neg), 6),
            "value_at_or_above_zero_usd": round(sum(r["mwh"] * r["price_usd_mwh"] for r in rows if r["price_usd_mwh"] >= 0), 6)}


def card(rows, meta, n):
    val = n["value_usd"]
    money = f"USD {fmt(val / 1e6, 1)} million" if abs(val) >= 1e6 else f"USD {fmt(val, 0)}"
    share = n["mwh_below_zero"] / n["mwh"] * 100 if n["mwh"] else 0
    sub = (f"CAISO curtailed {fmt(n['mwh'], 0)} MWh of {meta['what']} in {meta['label']} in the {fmt(n['hours'], 0)} clock hours compared; valued at "
           f"the day-ahead price of each hour it was curtailed ({meta['where']}), that energy was worth {'a net ' if val < 0 else ''}{money}, USD {fmt(n['value_per_mwh'], 2)} per "
           f"MWh curtailed; {fmt(n['mwh_below_zero'], 0)} MWh of it ({fmt(share, 1)}%) fell in hours priced below zero, which count below zero in "
           "that sum")
    lack = (f" {fmt(meta['lack_hours'], 0)} curtailment hour{'s' if meta['lack_hours'] != 1 else ''} lacked a price and {'are' if meta['lack_hours'] != 1 else 'is'} left out ({fmt(meta['lack_mwh'], 0)} of the {fmt(meta['all_mwh'], 0)} "
            "MWh)." if meta["lack_hours"] else " Every curtailment hour held a price.")
    why = (f"CAISO's curtailment record summed into clock hours of Pacific standard time (UTC-8 all year), each hour's MWh times the hour's day-ahead "
           f"price at {meta['where']}, summed." + lack + f" Valued at the hours priced at or above zero alone, it was USD {fmt(n['value_at_or_above_zero_usd'] / 1e6, 1)} "
           "million. This is a value at the hub's day-ahead price, not what the plants lost or were paid: CAISO publishes one figure for its whole "
           "system and nothing says where on the grid a curtailment was, and much curtailment is economic, offered at or below zero.")
    by_m = {}
    for r in rows:
        k = r["hour_pst"][:7]
        by_m[k] = by_m.get(k, 0.0) + r["mwh"] * r["price_usd_mwh"]
    chart = {"kind": "bars_free", "x": list(by_m), "x_label": "Month, Pacific standard time",
             "series": [{"name": "Curtailed energy at the day-ahead price, USD", "type": "bar", "unit": "USD", "values": [round(v, 2) for v in by_m.values()]}],
             "y_left_label": "USD", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Curtailed energy", "MWh", fmt(n["mwh"], 0), "at the day-ahead price", money)]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_value). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
v = d["mwh"] * d["price_usd_mwh"]
print("hours=%%d" %% len(d))
print("mwh=%%.6f" %% d["mwh"].sum())
print("value_usd=%%.6f" %% v.sum())
print("value_per_mwh=%%.6f" %% (v.sum() / d["mwh"].sum()))
print("mwh_below_zero=%%.6f" %% d.loc[d["price_usd_mwh"] < 0, "mwh"].sum())
print("value_at_or_above_zero_usd=%%.6f" %% v[d["price_usd_mwh"] >= 0].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_value: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mwh price_usd_mwh, replace force",
        "gen v = mwh * price_usd_mwh",
        'display "hours=" _N',
        "summarize mwh",
        "scalar m = r(sum)",
        'display "mwh=" %18.6f m',
        "summarize v",
        'display "value_usd=" %18.6f r(sum)',
        'display "value_per_mwh=" %12.6f r(sum) / m',
    ])


SOURCE_PATH = os.path.abspath(__file__)
