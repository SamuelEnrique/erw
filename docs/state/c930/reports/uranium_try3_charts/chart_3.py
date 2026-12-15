"""Reproduces chart_3.csv from the ERW table eia_uranium_marketing_annual alone (no ERW code): entity eia_uranium:us, variable enrichment_foreign_origin.
Written by runs/c905/ready.py on 2026-12-15. Usage: python chart_3.py [path/to/eia_uranium_marketing_annual.csv] > chart_3.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/eia_uranium_marketing_annual.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "eia_uranium:us" and r["variable"] == "enrichment_foreign_origin"]
mine = [r for r in mine if r.get("unit", "SWU") == "SWU"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-30:]      # a run draws the latest 30 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
