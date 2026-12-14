"""Reproduces chart_1.csv from the ERW table iso_curtailment_monthly alone (no ERW code): entity caiso:ISO, variable curtailed_solar_mwh.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_1.py [path/to/iso_curtailment_monthly.csv] > chart_1.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/iso_curtailment_monthly.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "caiso:ISO" and r["variable"] == "curtailed_solar_mwh"]
mine = [r for r in mine if r.get("unit", "MWh") == "MWh"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-240:]      # a run draws the latest 240 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
