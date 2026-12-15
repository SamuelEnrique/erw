"""Chain 910 (session 23073): a grid's average demand between two whole years, read with the csv module alone from eia930_demand_growth
(avg_demand_mw, P1Y), with the table's own growth columns beside it (avg_demand_growth_yoy_pct, avg_demand_growth_since_2019_pct) as a
cross-check of the percent. Usage: dem_73_handcheck.py <tables folder>"""
import csv
import os
import sys

folder = sys.argv[1]
CASES = [("eia930:ERCO", 2023, 2025), ("eia930:CISO", 2024, 2025), ("eia930:SWPP", 2019, 2025), ("eia930:US48", 2020, 2025),
         ("eia930:ERCO", 2021, 2025), ("eia930:CISO", 2021, 2025)]
v = {}
with open(os.path.join(folder, "eia930_demand_growth.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["freq"] == "P1Y" and r["variable"] in ("avg_demand_mw", "avg_demand_growth_yoy_pct", "avg_demand_growth_since_2019_pct"):
            v[(r["entity"], r["variable"], int(r["ts_utc"][:4]))] = float(r["value"])
for ent, a, b in CASES:
    x, y = v[(ent, "avg_demand_mw", a)], v[(ent, "avg_demand_mw", b)]
    pct = (y / x - 1) * 100
    cagr = ((y / x) ** (1 / (b - a)) - 1) * 100
    own = v.get((ent, "avg_demand_growth_yoy_pct", b)) if b - a == 1 else v.get((ent, "avg_demand_growth_since_2019_pct", b)) if a == 2019 else None
    print(f"{ent} {a} to {b}: {x:.1f} to {y:.1f} MW, {y - x:.4f} MW, {pct:.4f}%, {cagr:.4f}% a year; the table's own percent: {own}")
