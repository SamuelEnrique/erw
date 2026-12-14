"""Reproduces chart_2.csv: MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date). From the ERW table lbnl_interconnection_queue alone (no ERW code).
How: the capacity of the requests Berkeley Lab's Queued Up file marks withdrawn, summed by the year of their withdrawal date; a withdrawn request with no withdrawal date is counted in no year; from 2000, to the file's last request year and the last ended year, whichever is earlier.
Written by runs/c905/ready.py on 2026-12-14. Usage: python chart_2.py [path/to/lbnl_interconnection_queue.csv] > chart_2.csv
"""
import csv
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "warehouse/output/lbnl_interconnection_queue.csv"
lines = open(path, encoding="utf-8").read().splitlines()
head = 0
while lines[head].startswith("#"):
    head += 1
rows = list(csv.DictReader(lines[head:]))
def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None
by = {}
for r in rows:
    if r["q_status"] == "withdrawn" and r["wd_date"][:4].isdigit() and r["wd_date"][4:5] == "-":
        y = int(r["wd_date"][:4])
        n, mw = by.get(y, (0, 0.0))
        by[y] = (n + 1, mw + (num(r["capacity_mw"]) or 0.0))
last = 2025
years = [num(r.get("q_year")) for r in rows if num(r.get("q_year")) is not None]
if years:
    last = min(last, int(max(years)))
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for y in range(max(min(by), 2000), last + 1):
    n, mw = by.get(y, (0, 0.0))
    v = round(mw, 1)
    w.writerow([f"{y}-01-01", repr(v) if v != int(v) else int(v)])
