"""Chain 910 (session 23116): US private data center construction put in place by calendar year, csv module alone.

    <python> runs/c910/hand_116.py <census_c30_construction_monthly.csv> <year> <year>
"""
import csv
import sys

a, b = sys.argv[2], sys.argv[3]
acc = {a: [0.0, 0], b: [0.0, 0]}
seen = set()
with open(sys.argv[1], encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        m = r["ts_utc"][:7]
        if r["entity"] == "census_c30:private:data_center" and r["variable"] == "value_put_in_place" and m[:4] in acc and m not in seen:
            seen.add(m)
            acc[m[:4]][0] += float(r["value"])
            acc[m[:4]][1] += 1
print(a, acc[a], b, acc[b], "change", acc[b][0] - acc[a][0], "pct", round((acc[b][0] - acc[a][0]) / acc[a][0] * 100, 6))
