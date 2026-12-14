"""Reproduces chart_1.csv from the ERW table interconnection_durations_summary alone (no ERW code): entity lbnl_durations:caiso, variable median_months.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_1.py [path/to/interconnection_durations_summary.csv] > chart_1.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "runs/c875/tables/interconnection_durations_summary.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "lbnl_durations:caiso" and r["variable"] == "median_months"]
mine = [r for r in mine if r.get("unit", "month") == "month"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-30:]      # a run draws the latest 30 values
# a first or last year counting fewer than 5 of the projects it is computed from is not drawn
counts = {r["ts_utc"][:10]: float(r["value"] or 0) for r in rows if r["entity"] == "lbnl_durations:caiso" and r["variable"] == "projects"}
while pts and counts.get(pts[0][0], 0) < 5:
    pts = pts[1:]
while pts and counts.get(pts[-1][0], 0) < 5:
    pts = pts[:-1]
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
