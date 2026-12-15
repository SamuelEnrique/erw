"""Chain 910 (session 23056): the month figures of q_grid_co2_rate counted again with the csv module alone, nothing of the answer's code.
carbon_intensity_hourly, intensity_demand, plain mean of the hours of a month cut on the UTC clock; the hours of the day on the grid's
local standard time (ERCOT UTC-6). Usage: co2_56_handcheck.py <tables folder>"""
import csv
import os
import sys

path = os.path.join(sys.argv[1], "carbon_intensity_hourly.csv")
rate = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] == "intensity_demand" and r["entity"] in ("eia930:ERCO", "eia930:CISO") and r["value"] not in ("", None):
            rate[(r["entity"], r["ts_utc"])] = float(r["value"])


def month(entity, ym):
    v = [x for (e, t), x in rate.items() if e == entity and t.startswith(ym)]
    return len(v), sum(v) / len(v)


for entity, ym in (("eia930:ERCO", "2025-07"), ("eia930:CISO", "2025-04"), ("eia930:ERCO", "2025-04")):
    n, m = month(entity, ym)
    print(f"{entity} {ym}: hours {n}, mean kg per MWh {m:.4f}")
# both grids in April 2025 over the hours both hold
both = sorted({t for (e, t) in rate if e == "eia930:ERCO" and t.startswith("2025-04")} & {t for (e, t) in rate if e == "eia930:CISO" and t.startswith("2025-04")})
print("April 2025, hours both hold:", len(both), "| CISO", round(sum(rate[("eia930:CISO", t)] for t in both) / len(both), 4),
      "| ERCO", round(sum(rate[("eia930:ERCO", t)] for t in both) / len(both), 4))
# ERCOT, July 2025, by hour of the day on Central standard time (UTC-6)
by = {}
for (e, t), x in rate.items():
    if e == "eia930:ERCO" and t.startswith("2025-07"):
        k = (int(t[11:13]) - 6) % 24
        by.setdefault(k, []).append(x)
means = {k: sum(v) / len(v) for k, v in by.items()}
lo, hi = min(means, key=lambda k: (means[k], k)), max(means, key=lambda k: (means[k], -k))
print(f"ERCOT July 2025 by hour (CST): cleanest {lo:02d}:00 {means[lo]:.4f}; dirtiest {hi:02d}:00 {means[hi]:.4f}; apart {means[hi] - means[lo]:.4f}; "
      f"hours of the day held {len(means)}, each on days {min(len(v) for v in by.values())} to {max(len(v) for v in by.values())}")
