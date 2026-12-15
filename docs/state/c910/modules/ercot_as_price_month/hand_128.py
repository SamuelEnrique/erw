"""Chain 910 (session 23128): an ERCOT reserve product's mean of its daily day-ahead means over a month, csv module alone.

    <python> runs/c910/hand_128.py <ercot_as_prices_daily.csv> <product code> <YYYY-MM> [<YYYY-MM> ...]
"""
import csv
import sys

path, code, months = sys.argv[1], sys.argv[2], sys.argv[3:]
v, h = {m: [] for m in months}, {m: 0 for m in months}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        m = r["ts_utc"][:7]
        if r["entity"] == "ercot:" + code and m in v:
            if r["variable"] == "mcpc_dam_mean":
                v[m].append(float(r["value"]))
            elif r["variable"] == "mcpc_dam_hours":
                h[m] += int(float(r["value"]))
for m in months:
    print(code, m, "days", len(v[m]), "hours", h[m], f"mean {sum(v[m]) / len(v[m]):.6f}")
