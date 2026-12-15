"""Chain 910 (session 23056): the first and last hour, and the count of hours, of intensity_demand held for each balancing authority
in carbon_intensity_hourly. csv module only. Usage: ci_span.py <tables folder>"""
import csv
import os
import sys

path = os.path.join(sys.argv[1], "carbon_intensity_hourly.csv")
span = {}
with open(path, encoding="utf-8") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    for r in rows:
        if r["variable"] != "intensity_demand":
            continue
        e = r["entity"]
        t = r["ts_utc"]
        lo, hi, n, by_year = span.get(e, (t, t, 0, {}))
        by_year[t[:4]] = by_year.get(t[:4], 0) + 1
        span[e] = (min(lo, t), max(hi, t), n + 1, by_year)
for e, (lo, hi, n, by_year) in sorted(span.items()):
    print(e, lo, hi, n, " ".join(f"{y}:{c}" for y, c in sorted(by_year.items())))
if len(sys.argv) > 3:      # an entity and a year: its hours by month
    months = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["variable"] == "intensity_demand" and r["entity"] == sys.argv[2] and r["ts_utc"].startswith(sys.argv[3]):
                months[r["ts_utc"][:7]] = months.get(r["ts_utc"][:7], 0) + 1
    print(sys.argv[2], " ".join(f"{m}:{c}" for m, c in sorted(months.items())))
