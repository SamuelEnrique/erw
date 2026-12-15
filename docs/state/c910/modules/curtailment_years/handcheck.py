"""Chain 910 (session 23078): whole years of wind and solar curtailment in iso_curtailment_monthly, by grid (csv module only).
A year is whole when all twelve months hold the variable. Usage: curtail_years_check.py <tables folder>"""
import csv
import sys
from collections import defaultdict

with open(sys.argv[1] + "/iso_curtailment_monthly.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
print("entities", sorted({r["entity"] for r in rows}))
for ent in ("caiso:ISO", "spp:SPP"):
    for var in ("curtailed_wind_mwh", "curtailed_solar_mwh"):
        by = defaultdict(dict)
        for r in rows:
            if r["entity"] == ent and r["variable"] == var and r["value"].strip():
                by[r["ts_utc"][:4]][r["ts_utc"][5:7]] = float(r["value"])
        whole = {y: round(sum(m.values()), 3) for y, m in sorted(by.items()) if len(m) == 12}
        part = {y: len(m) for y, m in sorted(by.items()) if len(m) != 12}
        print(ent, var, "whole:", whole)
        print("   not whole (months held):", part)
