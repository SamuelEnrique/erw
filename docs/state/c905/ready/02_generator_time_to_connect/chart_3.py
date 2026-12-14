"""Reproduces chart_3.csv from the ERW table interconnection_agreements_by_grid alone (no ERW code): entity interconnection_agreements:caiso, variable mw_signed_in_year.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_3.py [path/to/interconnection_agreements_by_grid.csv] > chart_3.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/interconnection_agreements_by_grid.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "interconnection_agreements:caiso" and r["variable"] == "mw_signed_in_year"]
mine = [r for r in mine if r.get("unit", "MW") == "MW"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-30:]      # a run draws the latest 30 values
# a first or last year counting fewer than 5 of the projects_signed_in_year it is computed from is not drawn
counts = {r["ts_utc"][:10]: float(r["value"] or 0) for r in rows if r["entity"] == "interconnection_agreements:caiso" and r["variable"] == "projects_signed_in_year"}
while pts and counts.get(pts[0][0], 0) < 5:
    pts = pts[1:]
while pts and counts.get(pts[-1][0], 0) < 5:
    pts = pts[:-1]
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
