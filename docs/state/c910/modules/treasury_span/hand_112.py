"""Chain 910 (session 23112): a Treasury yield's mean, first, last, high and low over months, with the csv module alone.

    <python> runs/c910/hand_112.py <frb_treasury_yields.csv> <entity> <first YYYY-MM> <last YYYY-MM>
"""
import csv
import sys

path, ent, a, b = sys.argv[1:5]
days = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == ent and r["variable"] == "yield" and a <= r["ts_utc"][:7] <= b:
            days.setdefault(r["ts_utc"][:10], float(r["value"]))
k = sorted(days)
v = [days[x] for x in k]
print(ent, a, b, "days", len(v), "mean", round(sum(v) / len(v), 6), "first", k[0], v[0], "last", k[-1], v[-1], "high", max(v),
      "low", min(v), [x for x in k if days[x] == min(v)][:1])
