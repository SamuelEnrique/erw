"""Chain 910 (session 23076): projects in interconnection_durations by grid, fuel and year of operation (csv module only).
Usage: durations_check_76.py <tables folder>"""
import csv
import statistics
import sys
from collections import Counter

with open(sys.argv[1] + "/interconnection_durations.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
print("columns", list(rows[0].keys())[:14])
print("rows", len(rows))
c = Counter((r["grid"], r["fuel"], r["operation_year"]) for r in rows if r["grid"] == "ERCOT" and r["fuel"] == "Battery")
print("ERCOT Battery by year of operation", sorted(c.items(), key=lambda x: x[0][2]))
spp = [float(r["months_to_operation"]) for r in rows if r["grid"] == "SPP" and r["fuel"] == "Wind" and 2021 <= int(r["operation_year"]) <= 2025]
print("SPP Wind 2021-2025", len(spp), "median", round(statistics.median(spp), 3))
