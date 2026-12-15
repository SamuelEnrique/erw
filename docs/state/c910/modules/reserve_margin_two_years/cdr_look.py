"""Chain 910: which ERCOT CDR reports (vintages) the table holds and which summer seasons each covers, csv module alone.

    <python> runs/c910/cdr_look.py <ercot_cdr_reserve_margins.csv>
"""
import csv
import sys

by = {}
with open(sys.argv[1], encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] == "reserve_margin" and r["entity"].startswith("ercot_cdr:summer:peak_load"):
            by.setdefault((r["vintage"][:10], r["x_report"]), []).append((r["ts_utc"][:4], r["value"]))
for k in sorted(by):
    print(k, sorted(by[k]))
