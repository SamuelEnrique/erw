"""Reproduces chart_2.csv from the ERW table carb_lcfs_credit_prices alone (no ERW code): entity carb:lcfs_credit, variable credit_price_weekly_avg.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_2.py [path/to/carb_lcfs_credit_prices.csv] > chart_2.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/carb_lcfs_credit_prices.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "carb:lcfs_credit" and r["variable"] == "credit_price_weekly_avg"]
mine = [r for r in mine if r.get("unit", "USD/tCO2") == "USD/tCO2"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-240:]      # a run draws the latest 240 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
