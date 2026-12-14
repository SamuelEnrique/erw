"""Reproduces chart_3.csv from the ERW table afdc_vehicle_registrations_annual alone (no ERW code): entity afdc_reg:US, variable registrations_ev.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_3.py [path/to/afdc_vehicle_registrations_annual.csv] > chart_3.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/afdc_vehicle_registrations_annual.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "afdc_reg:US" and r["variable"] == "registrations_ev"]
mine = [r for r in mine if r.get("unit", "count") == "count"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-30:]      # a run draws the latest 30 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
