"""Chain 910 (session 23035): the hand check of fb04 and ga04 by another route: the csv module, no pandas, no module code.

    <python> runs\\c910\\mends35_hand.py <folder of the tables>

fb04: Berkeley Lab's completed projects (interconnection_durations), grid CAISO, fuel battery, year of operation 2024: the count, the
median months and the quartiles by the linear rule. ga04: iso_curtailment_monthly, caiso:ISO, curtailed_solar_mwh plus curtailed_wind_mwh
by month of 2025: the largest and the smallest month and the year's sum.
"""
import csv
import os
import sys
from collections import defaultdict

folder = sys.argv[1]


def rows(table):
    with open(os.path.join(folder, table + ".csv"), encoding="utf-8", newline="") as f:
        yield from csv.DictReader(line for line in f if not line.startswith("#"))


def quantile(v, q):      # the linear rule
    v = sorted(v)
    pos = (len(v) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (pos - lo)


fuels = defaultdict(int)
got = []
for r in rows("interconnection_durations"):
    if r["grid"] == "CAISO" and r["operation_year"] and int(float(r["operation_year"])) == 2024 and r["months_to_operation"]:
        fuels[r["fuel"]] += 1
        if "batter" in r["fuel"].lower():
            got.append((float(r["months_to_operation"]), float(r["capacity_mw"] or 0), r["fuel"]))
print("fb04: CAISO, operation 2024, projects by fuel:", dict(fuels))
m = [g[0] for g in got]
print(f"fb04: battery projects {len(m)}, median {quantile(m, 0.5):.2f}, p25 {quantile(m, 0.25):.2f}, p75 {quantile(m, 0.75):.2f}, MW {sum(g[1] for g in got):.2f}")

by = defaultdict(float)
for r in rows("iso_curtailment_monthly"):
    if r["entity"] == "caiso:ISO" and r["variable"] in ("curtailed_solar_mwh", "curtailed_wind_mwh") and r["ts_utc"].startswith("2025-") and r["value"] != "":
        by[r["ts_utc"][:7]] += float(r["value"])
top, low = max(by, key=by.get), min(by, key=by.get)
print(f"ga04: months {len(by)}, most {top} {by[top]:.3f} MWh, least {low} {by[low]:.3f} MWh, year {sum(by.values()):.3f} MWh")
