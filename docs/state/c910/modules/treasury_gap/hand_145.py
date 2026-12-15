"""Chain 910 (session 23145): the daily gap between two Treasury yields (frb_treasury_yields, variable yield), the longer maturity less
the shorter, on the business days both are held in a span of days; csv alone.

    <python> runs/c910/hand_145.py <frb_treasury_yields.csv> <long entity> <short entity> <first day> <last day>
"""
import csv
import sys

path, le, se, a, b = sys.argv[1:6]
y = {le: {}, se: {}}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] in y and r["variable"] == "yield" and a <= r["ts_utc"][:10] <= b:
            y[r["entity"]][r["ts_utc"][:10]] = float(r["value"])
days = sorted(set(y[le]) & set(y[se]))
g = [round(y[le][d] - y[se][d], 6) for d in days]
hi, lo = max(g), min(g)
print(le, "less", se, a, "to", b, "days", len(days), "one only", len(set(y[le]) ^ set(y[se])), "mean bp", round(sum(g) / len(g) * 100, 4),
      "highest", days[g.index(hi)], round(hi * 100, 2), "lowest", days[g.index(lo)], round(lo * 100, 2), "below zero", sum(1 for v in g if v < 0),
      "first", round(g[0] * 100, 2), "last", round(g[-1] * 100, 2))
