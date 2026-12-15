"""Chain 910 (session 23166): from carbon_intensity_hourly alone, the UTC hours of a year whose EIA-930 rate (intensity_demand) is below or
above a rate in kg per MWh.

    <python> runs/c910/hand_166.py <carbon_intensity_hourly.csv> <entity, e.g. eia930:ERCO> <year> <lt|gt> <kg>
"""
import csv
import sys

path, ent, year, op, kg = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
v = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == ent and r["variable"] == "intensity_demand" and r["ts_utc"][:4] == year and r["value"] != "":
            v.setdefault(r["ts_utc"], float(r["value"]))
meet = sum(1 for x in v.values() if (x < kg if op == "lt" else x > kg))
print(ent, year, op, kg, "hours held", len(v), "meeting", meet, "mean", round(sum(v.values()) / len(v), 4))
