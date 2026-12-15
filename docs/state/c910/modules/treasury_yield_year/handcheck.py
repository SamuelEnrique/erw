"""Chain 910 (session 23088): a Treasury yield over one calendar year, counted with the csv module only, no pandas and no code of the answer.

    <python> runs\\c910\\handcheck_treasury_year.py <folder of the tables> <entity> <year>      (entity as frb:tcm_10y)

From frb_treasury_yields.csv, variable yield, one row a business day (a day held twice is read once): the first and last business day of
the year and their yields, the last less the first, the mean, and the highest and lowest yield with the earliest day of each and the count
of days that share it.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, entity, year = sys.argv[1], sys.argv[2], sys.argv[3]
seen = {}
with open(os.path.join(folder, "frb_treasury_yields.csv"), encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] == entity and r[v] == "yield" and r[t][:4] == year and r[x] != "" and r[t][:10] not in seen:
            seen[r[t][:10]] = float(r[x])
days = sorted(seen)
vals = [seen[d] for d in days]
hi, lo = max(vals), min(vals)
print(f"{entity} {year}: {len(days)} business days, months held {len({d[5:7] for d in days})}")
print(f"first {days[0]} {vals[0]:.4f}; last {days[-1]} {vals[-1]:.4f}; last less first {vals[-1] - vals[0]:.4f} points")
print(f"mean {sum(vals) / len(vals):.6f}")
print(f"highest {hi:.4f} first on {min(d for d in days if seen[d] == hi)} ({vals.count(hi)} days); "
      f"lowest {lo:.4f} first on {min(d for d in days if seen[d] == lo)} ({vals.count(lo)} days)")
