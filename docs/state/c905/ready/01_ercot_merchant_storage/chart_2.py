"""Reproduces chart_2.csv from the ERW table storage_buildout_monthly alone (no ERW code): entity iso:ercot, variable battery_operating_mw_net_added_12m.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_2.py [path/to/storage_buildout_monthly.csv] > chart_2.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/storage_buildout_monthly.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "iso:ercot" and r["variable"] == "battery_operating_mw_net_added_12m"]
mine = [r for r in mine if r.get("unit", "MW") == "MW"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-240:]      # a run draws the latest 240 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
