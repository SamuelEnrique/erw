"""Chain 906, Part C: check a large-load run's two carbon rates on the real tables against readers the run does not use.

    python runs/c906/check_large_real.py OUTPUT_FOLDER RUN_FOLDER

- The marginal rate of every interval against the battery tab's own AVERT profile
  (warehouse/derived/battery_carbon_marginal.py, profile(), imported from this checkout), read from
  OUTPUT_FOLDER/epa_avert_marginal_co2_hourly.csv.
- The average rate of every interval against OUTPUT_FOLDER/carbon_intensity_hourly.csv read in chunks with pandas
  (eia930:ERCO, intensity_demand, the hour the interval starts in).

OUTPUT_FOLDER is read and nothing is written. Prints the counts and the largest difference of each; exit 0 when both
are below 1e-9 kg per MWh.
"""
import csv
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import battery_carbon_marginal as bcm  # noqa: E402

output, run = sys.argv[1], sys.argv[2]
with open(os.path.join(run, "large_intervals.csv"), encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

prof, lo, hi = bcm.profile(output, "avert:texas")
worst_m = 0.0
for r in rows:
    t = pd.Timestamp(r["ts_utc"]) + pd.Timedelta(hours=bcm.STANDARD_UTC["avert:texas"])
    worst_m = max(worst_m, abs(prof[(t.month, t.hour)] - float(r["marginal_kg_per_mwh"])))
print(f"marginal: {len(rows)} intervals against the battery tab's profile ({len(prof)} cells, {lo} to {hi} hours a "
      f"cell); largest difference {worst_m:.3g} kg/MWh")

path = os.path.join(output, "carbon_intensity_hourly.csv")
with open(path, encoding="utf-8") as f:
    skip = 0
    for line in f:
        if not line.startswith("#"):
            break
        skip += 1
first = min(r["ts_utc"] for r in rows)[:13]
avg = {}
for part in pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str,
                        chunksize=300_000):
    hit = part[(part["entity"] == "eia930:ERCO") & (part["variable"] == "intensity_demand")
               & (part["ts_utc"] >= first)]
    for ts, v in zip(hit["ts_utc"], hit["value"]):
        avg[ts] = float(v)
worst_a, missing = 0.0, 0
for r in rows:
    hour = r["ts_utc"][:13] + ":00:00Z"
    if hour not in avg:
        missing += 1
        continue
    worst_a = max(worst_a, abs(avg[hour] - float(r["average_kg_per_mwh"])))
print(f"average: {len(rows) - missing} intervals against the table read in chunks, {missing} hours not in it; "
      f"largest difference {worst_a:.3g} kg/MWh")
sys.exit(0 if worst_m < 1e-9 and worst_a < 1e-9 else 1)
