"""Chain 910 (session 23164): from frb_treasury_yields alone, a maturity's mean over two spans of days (first and last day included).

    <python> runs/c910/hand_164.py <frb_treasury_yields.csv> <entity> <a first> <a last> <b first> <b last>
"""
import csv
import sys

path, ent, a1, a2, b1, b2 = sys.argv[1:7]
day = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == ent and r["variable"] == "yield" and r["value"] != "":
            day.setdefault(r["ts_utc"][:10], float(r["value"]))
for lo, hi in ((a1, a2), (b1, b2)):
    v = [x for k, x in day.items() if lo <= k <= hi]
    print(ent, lo, hi, "days", len(v), "mean", round(sum(v) / len(v), 6))
