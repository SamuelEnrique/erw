"""Chain 910 (session 23057): the hour counts of q_grid_co2_rate counted again with the csv module alone, nothing of the answer's code.
carbon_intensity_hourly, intensity_demand; the hours of the period on the UTC clock; an hour counted when its rate meets the condition.
Usage: co2_57_handcheck.py <tables folder>"""
import csv
import os
import sys

path = os.path.join(sys.argv[1], "carbon_intensity_hourly.csv")
rate = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] == "intensity_demand" and r["entity"] in ("eia930:ERCO", "eia930:CISO") and r["value"] not in ("", None):
            rate[(r["entity"], r["ts_utc"])] = float(r["value"])


def hours(entity, prefix):
    return {t: x for (e, t), x in rate.items() if e == entity and t.startswith(prefix)}


for label, entity, prefix, test in (("CAISO 2025 below 100", "eia930:CISO", "2025", lambda x: x < 100),
                                    ("ERCOT 2025 below 300", "eia930:ERCO", "2025", lambda x: x < 300),
                                    ("CAISO 2025 at or below 150", "eia930:CISO", "2025", lambda x: x <= 150),
                                    ("ERCOT July 2025 above 400", "eia930:ERCO", "2025-07", lambda x: x > 400),
                                    ("ERCOT 2025 below 1000", "eia930:ERCO", "2025", lambda x: x < 1000)):
    h = hours(entity, prefix)
    met = sum(1 for x in h.values() if test(x))
    print(f"{label}: {met} of {len(h)} hours held ({met / len(h) * 100:.4f}%)")
ca, tx = hours("eia930:CISO", "2025"), hours("eia930:ERCO", "2025")
both = sorted(set(ca) & set(tx))
print(f"2025, hours both hold: {len(both)} | below 250: CAISO {sum(1 for t in both if ca[t] < 250)}, ERCOT {sum(1 for t in both if tx[t] < 250)}")
