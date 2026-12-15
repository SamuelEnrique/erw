"""Chain 910 (session 23117): the requests that entered a Berkeley Lab region's queue in a year, by status, csv module alone.

    <python> runs/c910/hand_117.py <lbnl_interconnection_queue.csv> <region> <year>
"""
import collections
import csv
import sys

path, region, year = sys.argv[1:4]
c = collections.Counter()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        qy = (r["q_year"] or "").strip()
        if r["region"] == region and qy and str(int(float(qy))) == year:
            c[r["status"].strip() or "unknown"] += 1
print(region, year, dict(c), "entered", sum(c.values()))
