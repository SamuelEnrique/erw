"""Chain 910 (session 23082): a hand check of a spot price's yearly means, the csv module only, no code shared with the answer.
Usage: handcheck_spot_years.py <tables folder> <entity> <year> [<year> ...]"""
import csv
import os
import sys

folder, entity, years = sys.argv[1], sys.argv[2], [int(y) for y in sys.argv[3:]]
vals = {}
with open(os.path.join(folder, "eia_fuel_spot_prices.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == entity and r["variable"] == "spot_price" and int(r["ts_utc"][:4]) in years:
            vals.setdefault(int(r["ts_utc"][:4]), []).append(float(r["value"]))
mean = {y: sum(v) / len(v) for y, v in vals.items()}
for y in years:
    print(f"{entity} {y}: {len(vals.get(y, []))} trading days, mean {mean[y]:.6f}")
a, b = years[0], years[-1]
print(f"{a} to {b}: change {mean[b] - mean[a]:.6f}, {(mean[b] - mean[a]) / mean[a] * 100:.4f} percent")
