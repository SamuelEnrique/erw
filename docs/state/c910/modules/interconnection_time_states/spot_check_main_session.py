"""Chain 910 (session 23028): the main session's own spot check of the waits-by-state answer, by the csv module.

    <python> runs\\c910\\its_spot.py <path of interconnection_durations.csv>

Prints, for the five regions read and years of operation 2021 to 2025, the count and median months of each state (all fuels) and of
solar alone, for the states with ten projects or more.
"""
import csv
import statistics
import sys
from collections import defaultdict

REGIONS = {"CAISO", "ERCOT", "SPP", "West", "Southeast"}
every, solar = defaultdict(list), defaultdict(list)
with open(sys.argv[1], encoding="utf-8", newline="") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    cols = rows.fieldnames
    for r in rows:
        if r["grid"] not in REGIONS or not r["operation_year"] or not r["months_to_operation"]:
            continue
        if not 2021 <= int(float(r["operation_year"])) <= 2025:
            continue
        m = float(r["months_to_operation"])
        every[r["state"].strip()].append(m)
        if r["fuel"].strip().lower() == "solar":
            solar[r["state"].strip()].append(m)
print("columns:", cols)
print("projects:", sum(len(v) for v in every.values()), "| with no state:", len(every.get("", [])))
for name, d in (("all fuels", every), ("solar", solar)):
    for s, v in sorted(d.items(), key=lambda kv: -statistics.median(kv[1])):
        if s and len(v) >= 10:
            print(f"{name}: {s} median {statistics.median(v):.2f} months, {len(v)} projects")
