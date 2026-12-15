"""Chain 910 (session 23029): the curtailment-hours price and CO2 card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_curtailment_hours_price_co2.py

The csv module only: no pandas, and no code shared with q_curtailment_hours_price_co2.py, q_caiso_curtailment_hours.py
or q_flat_load_dollars_tons.py (json reads the stored card, nothing else). Each table's file is streamed line by line
from the main copy's linked folder and the hours are kept in plain dictionaries. What each stored card was asked (its
period, fuels, threshold, hub and load) is written in CASES below, from the question as typed; every headline figure is
then recomputed from the tables' rows and printed beside the card's, rounded as the card shows it.
"""
import csv
import json
import os
import sys

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "docs", "state", "c910", "modules",
                   "curtailment_hours_price_co2")
SP15, NP15 = "TH_SP15_GEN-APND", "TH_NP15_GEN-APND"
Y2025 = ("2025-01-01T08:00:00Z", "2026-01-01T08:00:00Z", 8760)      # the Pacific standard year 2025 in UTC (UTC-8), and its hours
LAST12 = ("2025-12-01T08:00:00Z", "2026-12-01T08:00:00Z", 8760)      # December 2025 to November 2026, Pacific standard time
# folder of the stored card, what it holds, period, fuels, threshold in MWh (an hour counts when above it), hubs of the price, the load in MW
CASES = [("", "Q1 (the example): 2025, wind or solar, price and CO2", Y2025, ("solar", "wind"), 0.0, (SP15, NP15), None),
         ("q2_load", "Q2: a 50 MW load, 2025", Y2025, ("solar", "wind"), 0.0, (SP15, NP15), 50.0),
         ("q3_hours_of_day", "Q3: the hours of the day, 2025", Y2025, ("solar", "wind"), 0.0, (SP15, NP15), None),
         ("fa04_sp15", "fa04: the price at SP15 alone, 2025", Y2025, ("solar", "wind"), 0.0, (SP15,), None),
         ("solar_price", "solar alone, 2025", Y2025, ("solar",), 0.0, (SP15, NP15), None),
         ("fc03", "fc03: a 50 MW load in the solar curtailment hours, 2025", Y2025, ("solar",), 0.0, (SP15, NP15), 50.0),
         ("threshold", "more than 500 MWh, 2025", Y2025, ("solar", "wind"), 500.0, (SP15, NP15), None),
         ("last12", "the last twelve whole months (December 2025 to November 2026)", LAST12, ("solar", "wind"), 0.0, (SP15, NP15), None)]
LO, HI = Y2025[0], LAST12[1]      # every row read lies in this span


def stream(table):
    """(header, rows as lists) of one table's file, its comment lines skipped."""
    f = open(IN + "\\" + table + ".csv", encoding="utf-8", newline="")
    pos = f.tell()
    line = f.readline()
    while line.startswith("#"):
        pos = f.tell()
        line = f.readline()
    f.seek(pos)
    rd = csv.reader(f)
    return next(rd), rd


# 1. curtailment: MWh by clock hour (UTC) and fuel. A five-minute row is MW, counted as MW x 5/60 MWh; an hourly row (2026 on) is MWh.
head, rd = stream("caiso_curtailment_intervals")
E, V, T, X, U, F = (head.index(c) for c in ("entity", "variable", "ts_utc", "value", "unit", "freq"))
curt = {"solar": {}, "wind": {}}
n_rows = 0
for r in rd:
    if r[E] != "caiso:ISO" or r[F] not in ("PT5M", "PT1H") or not (LO <= r[T] < HI):
        continue
    parts = r[V].split("_")
    if parts[0] != "curtailed" or parts[1] not in curt:
        continue
    if (r[F], r[U]) not in (("PT5M", "MW"), ("PT1H", "MWh")):
        sys.exit("a row of a kind not known: " + ",".join(r[:7]))
    v = float(r[X]) * (5.0 / 60.0 if r[F] == "PT5M" else 1.0)
    if v <= 0:
        continue
    h = r[T][:13]
    curt[parts[1]][h] = curt[parts[1]].get(h, 0.0) + v
    n_rows += 1
print(f"caiso_curtailment_intervals: {n_rows:,} rows above zero from {LO} to {HI}; hours with solar {len(curt['solar']):,}, with wind {len(curt['wind']):,}")

# 2. day-ahead prices by hub and hour: the history's row first, the daily table's only for an hour the history lacks
price = {SP15: {}, NP15: {}}
for table in ("iso_hub_prices_history", "iso_dam_hub_prices"):
    head, rd = stream(table)
    T, X, M, N = (head.index(c) for c in ("ts_utc", "value", "market", "node"))
    seen = {SP15: set(), NP15: set()}
    for r in rd:
        if r[M] != "caiso_dam" or r[N] not in price or not (LO <= r[T] < HI) or not r[T].endswith(":00:00Z"):
            continue
        h = r[T][:13]
        if h in price[r[N]]:      # held already (an earlier row of this table, or the history)
            continue
        price[r[N]][h] = float(r[X])
        seen[r[N]].add(h)
    print(f"{table}: hours taken for SP15 {len(seen[SP15]):,}, for NP15 {len(seen[NP15]):,}")

# 3. the grid's average CO2 rate by hour: EIA-930's CISO, intensity_demand, the last row of an hour, an empty value left out
head, rd = stream("carbon_intensity_hourly")
E, V, T, X = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
rate = {}
for r in rd:
    if r[E] == "eia930:CISO" and r[V] == "intensity_demand" and r[X] != "" and LO <= r[T] < HI:
        rate[r[T][:13]] = float(r[X])
print(f"carbon_intensity_hourly: hours with a rate {len(rate):,}")


def shown(key, value):
    """A figure rounded as the card shows it."""
    if key.endswith("_usd_mwh"):
        return round(value, 2)
    if key.endswith("_kg_mwh") or key.endswith("_pct"):
        return round(value, 1)
    if key.endswith("_usd"):
        return round(value / 1e6, 2)      # the card gives millions of dollars to two places
    return round(value)


bad = 0
for folder, what, (lo, hi, total), fuels, thr, hubs, mw in CASES:
    with open(os.path.join(OUT, folder, "curtailment_hours_price_co2.json"), encoding="utf-8") as f:
        card = json.load(f)
    n = card["numbers"]
    inside = lambda h: lo[:13] <= h < hi[:13]      # noqa: E731
    mwh = {}
    for fuel in fuels:
        for h, v in curt[fuel].items():
            if inside(h):
                mwh[h] = mwh.get(h, 0.0) + v
    mwh = {h: round(v, 6) for h, v in mwh.items()}
    counted = {h: v for h, v in mwh.items() if v > thr}
    p = {}
    for h, v in price[hubs[0]].items():
        if inside(h) and all(h in price[x] for x in hubs):
            p[h] = sum(price[x][h] for x in hubs) / len(hubs)
    rt = {h: v for h, v in rate.items() if inside(h)}
    joint = [h for h in p if h in rt]
    c = [h for h in joint if h in counted]
    o = [h for h in joint if h not in counted]
    left = [h for h in counted if h not in p or h not in rt]
    by_hod = {}
    for h, v in counted.items():
        k = (int(h[11:13]) - 8) % 24      # the hour of the day, Pacific standard time
        by_hod[k] = by_hod.get(k, 0.0) + v
    top = sorted(by_hod, key=lambda k: -by_hod[k])[:3]
    ctop = [h for h in c if (int(h[11:13]) - 8) % 24 in top]
    hand = {"hours_period": total, "hours_with_price": len(p), "hours_with_rate": len(rt), "hours_compared": len(joint),
            "curtailment_hours": len(c), "other_hours": len(o), "curtailed_mwh": sum(counted[h] for h in c),
            "curtailment_hours_not_compared": len(left), "curtailed_mwh_not_compared": sum(counted[h] for h in left),
            "share_compared_pct": len(joint) / total * 100, "share_curtailment_hours_pct": len(c) / len(joint) * 100,
            "price_curtailment_usd_mwh": sum(p[h] for h in c) / len(c), "price_other_usd_mwh": sum(p[h] for h in o) / len(o),
            "price_all_usd_mwh": sum(p[h] for h in joint) / len(joint),
            "rate_curtailment_kg_mwh": sum(rt[h] for h in c) / len(c), "rate_other_kg_mwh": sum(rt[h] for h in o) / len(o),
            "rate_all_kg_mwh": sum(rt[h] for h in joint) / len(joint),
            "curtailed_mwh_all": sum(counted.values()), "top_hour_1": top[0], "top_hour_2": top[1], "top_hour_3": top[2],
            "top_hours_mwh": sum(by_hod[k] for k in top), "top_hours_share_pct": sum(by_hod[k] for k in top) / sum(counted.values()) * 100,
            "top_hours_curtailment_hours": len(ctop), "top_hours_price_curtailment_usd_mwh": sum(p[h] for h in ctop) / len(ctop),
            "top_hours_rate_curtailment_kg_mwh": sum(rt[h] for h in ctop) / len(ctop)}
    hand["price_apart_usd_mwh"] = hand["price_curtailment_usd_mwh"] - hand["price_other_usd_mwh"]
    hand["rate_apart_kg_mwh"] = hand["rate_curtailment_kg_mwh"] - hand["rate_other_kg_mwh"]
    if thr:
        hand["curtailed_mwh_other_hours"] = sum(v for h, v in mwh.items() if h not in counted and h in p and h in rt)
    if mw:
        hand.update({"load_curtailment_mwh": mw * len(c), "load_curtailment_usd": mw * sum(p[h] for h in c),
                     "load_curtailment_t": mw * sum(rt[h] for h in c) / 1000, "load_all_mwh": mw * len(joint),
                     "load_all_usd": mw * sum(p[h] for h in joint), "load_all_t": mw * sum(rt[h] for h in joint) / 1000})
    print(f"\n== {what}  [{folder or 'the folder itself'}]")
    print(f"   question: {card.get('question', '')}")
    print(f"   {'figure':40} {'by hand':>18} {'the card':>18}   as shown: hand / card")
    for key, value in hand.items():
        if key not in n:
            print(f"   {key:40} {value:>18.4f} {'(not on the card)':>18}   MISSING")
            bad += 1
            continue
        a, b = shown(key, value), shown(key, n[key])
        ok = a == b
        bad += not ok
        print(f"   {key:40} {value:>18.4f} {n[key]:>18.4f}   {a} / {b}   {'match' if ok else 'DIFFERENT'}")
    if mw:      # the dollars to the cent and the tons to the kilogram, beside the card's rounding above
        for key in ("load_curtailment_usd", "load_all_usd", "load_curtailment_t", "load_all_t"):
            print(f"   {key + ' (apart)':40} {abs(hand[key] - n[key]):>18.6f}")
print(f"\nfigures that differ from the card as it shows them: {bad}")
sys.exit(1 if bad else 0)
