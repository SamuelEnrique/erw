"""Chain 910 (session 23103): the widest and narrowest month of the evening premium, with the csv module alone.

    <python> runs/c910/hand_103.py <ercot_peak_premium_monthly.csv> <node> <year>
"""
import calendar
import csv
import sys

path, node, year = sys.argv[1], sys.argv[2], sys.argv[3]
prem, n = {}, {}
with open(path, encoding="utf-8") as f:
    rows = csv.DictReader(line for line in f if not line.startswith("#"))
    for r in rows:
        if r["entity"] != "ercot:" + node or not r["ts_utc"].startswith(year):
            continue
        if r["variable"] == "peak_minus_midday_median":
            prem[r["ts_utc"][:7]] = float(r["value"])
        elif r["variable"] == "n_intervals":
            n[r["ts_utc"][:7]] = int(float(r["value"]))
ranked = {}
for m, v in sorted(prem.items()):
    y, mo = int(m[:4]), int(m[5:])
    need = calendar.monthrange(y, mo)[1] * 96 - (4 if mo == 3 else 0)
    print(m, v, n.get(m), "ranked" if n.get(m, 0) >= need else "short")
    if n.get(m, 0) >= need:
        ranked[m] = v
hi = max(ranked, key=lambda m: (ranked[m], -int(m.replace("-", ""))))
lo = min(ranked, key=lambda m: (ranked[m], int(m.replace("-", ""))))
print("months_ranked", len(ranked), "widest", hi, ranked[hi], "narrowest", lo, ranked[lo], "apart", round(ranked[hi] - ranked[lo], 4))
