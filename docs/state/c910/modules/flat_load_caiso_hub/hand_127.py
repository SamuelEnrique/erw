"""Chain 910 (session 23127): a flat load at one CAISO hub over a UTC year, dollars and tons of CO2 in the hours both are held, csv alone.

    <python> runs/c910/hand_127.py <in folder> <node> <year> <MW>
The price is the history's hourly day-ahead row (market caiso_dam), else the daily table's; the CO2 rate is eia930:CISO intensity_demand
(kg per MWh), the last row of an hour kept.
"""
import csv
import os
import sys

folder, node, year, mw = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])


def rows(name):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        yield from csv.DictReader(line for line in f if not line.startswith("#"))


price = {}
for table in ("iso_hub_prices_history.csv", "iso_dam_hub_prices.csv"):
    for r in rows(table):
        t = r["ts_utc"]
        if r["market"] == "caiso_dam" and r["node"] == node and t.startswith(year) and t.endswith(":00:00Z") and t not in price:
            price[t] = float(r["value"])
rate = {}
for r in rows("carbon_intensity_hourly.csv"):
    if r["entity"] == "eia930:CISO" and r["variable"] == "intensity_demand" and r["value"] != "" and r["ts_utc"].startswith(year):
        rate[r["ts_utc"]] = float(r["value"])
both = sorted(set(price) & set(rate))
usd = sum(price[t] for t in both) * mw
tons = sum(rate[t] for t in both) * mw / 1000
print(node, year, mw, "price hours", len(price), "rate hours", len(rate), "both", len(both), f"usd {usd:,.2f}", f"t {tons:,.3f}")
