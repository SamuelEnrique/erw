"""Chain 910 (session 23108): ERCOT's CDR, the latest report's capacity and firm peak load for a summer, with the csv module alone.

    <python> runs/c910/hand_108.py <ercot_cdr_reserve_margins.csv> <year>
"""
import csv
import sys

path, year = sys.argv[1], sys.argv[2]
rows = []
with open(path, encoding="utf-8") as f:
    rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
latest = max(r["vintage"] for r in rows)
v = {r["variable"]: float(r["value"]) for r in rows
     if r["vintage"] == latest and r["entity"] == "ercot_cdr:summer:peak_load" and r["ts_utc"].startswith(year)}
print("posted", latest[:10], "year", year, "total_capacity", round(v["total_capacity"], 3), "firm_peak_load", round(v["firm_peak_load"], 3),
      "reserve_margin", round(v["reserve_margin"], 4), "recomputed", round((v["total_capacity"] - v["firm_peak_load"]) / v["firm_peak_load"] * 100, 4),
      "operational+dc_ties+planned", round(v["operational_total"] + v["dc_ties"] + v["planned_total"], 3))
