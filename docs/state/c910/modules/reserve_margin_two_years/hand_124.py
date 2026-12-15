"""Chain 910 (session 23124): ERCOT's CDR reserve margins for the summers of two years, at both hours, from each report held, csv alone.

    <python> runs/c910/hand_124.py <ercot_cdr_reserve_margins.csv> <year> <year>
"""
import csv
import sys

path, years = sys.argv[1], sys.argv[2:4]
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] == "reserve_margin" and r["entity"].startswith("ercot_cdr:summer:") and r["ts_utc"][:4] in years:
            print(r["vintage"][:10], r["entity"], r["ts_utc"][:4], f"{float(r['value']):.4f}")
