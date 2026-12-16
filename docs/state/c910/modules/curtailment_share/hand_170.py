"""Chain 910 (session 23170): from iso_curtailment_monthly alone, a grid's curtailed and produced MWh of one fuel over months named, and the
share curtailed of curtailed plus produced.

    <python> runs/c910/hand_170.py <iso_curtailment_monthly.csv> <entity> <curtailed variable> <output variable> <YYYY-MM> [<YYYY-MM> ...]
"""
import csv
import sys

path, ent, cur, out = sys.argv[1:5]
months = set(sys.argv[5:])
v = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == ent and r["variable"] in (cur, out) and r["ts_utc"][:7] in months:
            v[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
c = sum(v[(cur, m)] for m in months)
o = sum(v[(out, m)] for m in months)
print(ent, sorted(months), "curtailed", round(c, 3), "output", round(o, 3), "share", round(c / (c + o) * 100, 6), "of output", round(c / o * 100, 6))
