"""Chain 910 (session 23097): wind curtailed in 2025 and 2024, SPP and CAISO, summed with the csv module alone from iso_curtailment_monthly.

    <python> runs/c910/handcheck_md06.py <tables folder>
"""
import csv
import os
import sys

sums = {}
with open(os.path.join(sys.argv[1], "iso_curtailment_monthly.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] in ("spp:SPP", "caiso:ISO") and r["variable"] == "curtailed_wind_mwh" and r["ts_utc"][:4] in ("2024", "2025"):
            k = (r["entity"], r["ts_utc"][:4])
            s = sums.setdefault(k, [0.0, 0])
            s[0] += float(r["value"])
            s[1] += 1
for k in sorted(sums):
    print(f"{k[0]} {k[1]}: {sums[k][0]:,.3f} MWh from {sums[k][1]} months")
d = sums[("spp:SPP", "2025")][0] - sums[("caiso:ISO", "2025")][0]
print(f"2025, SPP less CAISO: {d:,.3f} MWh")
