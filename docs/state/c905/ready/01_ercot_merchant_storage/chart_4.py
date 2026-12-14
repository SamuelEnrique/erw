"""Reproduces chart_4.csv from the ERW table ercot_storage_dam_awards_monthly alone (no ERW code): entity ercot:esr_fleet, variable revenue_ancillary_usd_per_mw.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_4.py [path/to/ercot_storage_dam_awards_monthly.csv] > chart_4.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/ercot_storage_dam_awards_monthly.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):      # the provenance header: counted, never read as rows
    head += 1
rows = list(csv.DictReader(lines[head:]))
mine = [r for r in rows if r["entity"] == "ercot:esr_fleet" and r["variable"] == "revenue_ancillary_usd_per_mw"]
mine = [r for r in mine if r.get("unit", "USD/MW") == "USD/MW"]
mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection
# a month the table held in part (fewer days held than the month has) is not drawn
days = {(r["ts_utc"][:10], r["variable"]): float(r["value"]) for r in rows if r["entity"] == "ercot:esr_fleet" and r["variable"] in ("days_held", "days_in_month")}
mine = [r for r in mine if days.get((r["ts_utc"][:10], "days_held"), -1) >= days.get((r["ts_utc"][:10], "days_in_month"), 1e9)]
pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))
pts = pts[-240:]      # a run draws the latest 240 values
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for p, v in pts:
    w.writerow([p, repr(v) if v != int(v) else int(v)])
