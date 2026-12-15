"""Chain 910 (session 23080): a hand check of one year-end of battery_fleet_years for one grid's balancing area. The csv module only.

For the entity named (iso:caiso by default) and each December named, it prints battery_operating_mw and, by another route, the sum of
the entity's duration buckets (battery_operating_mw_<bucket>), which the method note says sum to the same MW. Only these two entities'
rows are read; no held grid's row is printed.

    python runs/c910/handcheck_fleet_one_end.py <tables folder> [entity] [year ...]
"""
import csv
import os
import sys

folder = sys.argv[1]
entity = sys.argv[2] if len(sys.argv) > 2 else "iso:caiso"
years = [int(y) for y in sys.argv[3:]] or [2024]
total, buckets = {}, {}
with open(os.path.join(folder, "storage_buildout_monthly.csv"), encoding="utf-8") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    for r in rows:
        if r["entity"] != entity:
            continue
        month = r["ts_utc"][:7]
        if r["variable"] == "battery_operating_mw":
            total[month] = float(r["value"])
        elif r["variable"].startswith("battery_operating_mw_") and not r["variable"].endswith("_net_added_12m"):      # the five buckets only
            buckets.setdefault(month, []).append(float(r["value"]))
for y in years:
    m = f"{y}-12"
    t = total.get(m)
    b = buckets.get(m, [])
    print(f"{entity} {m}: battery_operating_mw {t:.4f}" if t is not None else f"{entity} {m}: no row",
          f"| {len(b)} duration buckets sum to {sum(b):.4f}" if b else "| no duration buckets",
          "| match" if t is not None and b and abs(sum(b) - t) < 0.001 else "")
print(f"months held for {entity}: {min(total)} to {max(total)}" if total else "none")
