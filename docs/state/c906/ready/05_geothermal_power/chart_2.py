"""Reproduces chart_2.csv from the ERW table eia_capacity_factors_monthly alone (no ERW code): entity eia_epa_cf:geothermal:all, variable capacity_factor.
Written by runs/c905/ready.py on 2026-12-15. Usage: python chart_2.py [path/to/eia_capacity_factors_monthly.csv] > chart_2.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/eia_capacity_factors_monthly.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "eia_epa_cf:geothermal:all" and r["variable"] == "capacity_factor"]
mine = [r for r in mine if r.get("unit", "ratio") == "ratio"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
# a month that had not ended when the table was retrieved (its header's Retrieved line) is not drawn
import re
top = "\n".join(lines[:head])
m = re.search(r"[Rr]etrieved[^0-9]*(\d{4})-?(\d{2})", top)
if m and pts and pts[-1][0][:7] == f"{m.group(1)}-{m.group(2)}":
    pts = pts[:-1]
pts = pts[-240:]      # a run draws the latest 240 values
if pts and all(0 <= v <= 1 for _, v in pts):      # a ratio is shown as percent, as its publisher prints it
    pts = [(p, round(v * 100, 4)) for p, v in pts]
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
