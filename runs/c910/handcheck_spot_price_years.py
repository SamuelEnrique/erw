"""Chain 910, builder 3: the hand check of spot_price_years by another route.

The csv module only, no pandas and no code of the module: Henry Hub's rows of eia_fuel_spot_prices from the table's
file, each year's trading days added as exact decimals and divided by their count, the changes between consecutive years
taken from those means. Each headline number is printed beside the card's (docs/state/c910/modules/spot_price_years/
spot_price_years.json) and must match to the card's rounding (USD to the cent, percent to one place). Exit 1 if not.
"""
import csv
import json
import os
import sys
from decimal import Decimal

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.abspath(os.path.join(HERE, "..", "..", "docs", "state", "c910", "modules", "spot_price_years", "spot_price_years.json"))

days = {}
months = {}
latest = ""
with open(os.path.join(IN, "eia_fuel_spot_prices.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia:henry_hub" and r["variable"] == "spot_price":
            y = int(r["ts_utc"][:4])
            days.setdefault(y, []).append(Decimal(r["value"]))
            months.setdefault(y, set()).add(r["ts_utc"][5:7])
            latest = max(latest, r["ts_utc"][:10])
over = sorted(y for y in days if latest > f"{y}-12-31" and len(months[y]) == 12)      # a year over in the table, with trading days in every month
five = over[-5:]
mean = {y: sum(days[y]) / len(days[y]) for y in five}
steps = [(a, b, mean[b] - mean[a], (mean[b] - mean[a]) / mean[a] * 100) for a, b in zip(five, five[1:])]
big = max(steps, key=lambda s: abs(s[2]))
bigp = max(steps, key=lambda s: abs(s[3]))
mine = [("first_year", five[0], 0), ("last_year", five[-1], 0)]
for y in five:
    mine += [(f"mean_{y}", mean[y], 2), (f"days_{y}", len(days[y]), 0)]
mine += [("mean_last_usd", mean[five[-1]], 2), ("largest_change_from", big[0], 0), ("largest_change_to", big[1], 0), ("largest_change_usd", big[2], 2),
         ("largest_change_pct", big[3], 1), ("largest_pct_from", bigp[0], 0), ("largest_pct_to", bigp[1], 0), ("largest_pct_change_pct", bigp[3], 1),
         ("largest_pct_change_usd", bigp[2], 2), ("highest_year", max(five, key=lambda y: mean[y]), 0), ("lowest_year", min(five, key=lambda y: mean[y]), 0)]
with open(CARD, encoding="utf-8") as f:
    card = json.load(f)
print("question:", card["question"])
print("card:", card["subtitle"])
print("the latest trading day held:", latest, "| the five latest whole years:", five)
bad = 0
for key, value, nd in mine:
    c = card["numbers"][key]
    ok = round(float(c), nd) == round(float(value), nd)
    bad += not ok
    print(f"{key}: card {round(float(c), nd):,.{nd}f} | by hand {round(float(value), nd):,.{nd}f} | {'match' if ok else 'DIFFERENT'}")
print(f"{len(mine) - bad} of {len(mine)} match to the card's rounding")
sys.exit(1 if bad else 0)
