"""Reproduces chart_3.csv from the ERW table iso_queue_snapshot_summary alone (no ERW code): entity iso_queue:caiso, variable completed_count.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_3.py [path/to/iso_queue_snapshot_summary.csv] > chart_3.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/iso_queue_snapshot_summary.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "iso_queue:caiso" and r["variable"] == "completed_count"]
mine = [r for r in mine if r.get("unit", "count") == "count"]
mine = [r for r in mine if r.get("freq") == "P1Y"]      # the table's yearly rows alone
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = [p for p in pts if p[0][:4] != "2026"]      # the year not ended on 2026-12-14 is not drawn
pts = pts[-240:]      # a run draws the latest 240 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
