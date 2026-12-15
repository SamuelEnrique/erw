"""Chain 910 (session 23107): the mean spot price of Brent and WTI over a period, each over its own trading days, with the csv module alone.

    <python> runs/c910/hand_107.py <eia_fuel_spot_prices.csv> <first day YYYY-MM-DD> <day after the last>
"""
import csv
import sys

path, a, b = sys.argv[1:4]
vals = {"eia:brent": {}, "eia:wti_cushing": {}}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] in vals and a <= r["ts_utc"][:10] < b and r["value"] not in ("", None):
            vals[r["entity"]][r["ts_utc"][:10]] = float(r["value"])
m = {e: sum(v.values()) / len(v) for e, v in vals.items()}
for e, v in vals.items():
    print(e, "days", len(v), "mean", round(m[e], 6))
print("brent_less_wti", round(m["eia:brent"] - m["eia:wti_cushing"], 6))
