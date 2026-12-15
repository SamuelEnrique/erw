"""Chain 910 (session 23069): a grid's mean CO2 rate in an hour of the day, counted with the csv module alone. The rate is EIA-930's
intensity_demand (carbon_intensity_hourly), the last row of an hour kept; the period is the UTC calendar year; an hour of the day is the
UTC hour on the grid's standard clock (UTC-6 for ERCOT, UTC-8 for CAISO). For two grids, only the hours both hold are counted.
Usage: hod_69_handcheck.py <tables folder>"""
import csv
import os
import sys

folder = sys.argv[1]
BA = {"ERCOT": ("eia930:ERCO", -6), "CAISO": ("eia930:CISO", -8)}
rates = {g: {} for g in BA}
with open(os.path.join(folder, "carbon_intensity_hourly.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        for g, (ent, _off) in BA.items():
            if r["entity"] == ent and r["variable"] == "intensity_demand" and r["value"] != "" and r["ts_utc"].startswith("2025-"):
                rates[g][r["ts_utc"]] = float(r["value"])


def mean_at(g, hour, hours):
    off = BA[g][1]
    v = [rates[g][t] for t in hours if (int(t[11:13]) + off) % 24 == hour]
    return sum(v) / len(v), len(v)


for label, grids, pairs in (("alone", ["ERCOT"], [(19, 12)]), ("alone", ["CAISO"], [(12, 20)]), ("together", ["ERCOT", "CAISO"], [(6, 18)])):
    hours = set.intersection(*(set(rates[g]) for g in grids))
    for g in grids:
        for a, b in pairs:
            ma, na = mean_at(g, a, hours)
            mb, nb = mean_at(g, b, hours)
            print(f"{g} ({label}, {len(hours)} hours): hour {a:02d} {ma:.4f} ({na}), hour {b:02d} {mb:.4f} ({nb}), first less second {ma - mb:.4f}")
