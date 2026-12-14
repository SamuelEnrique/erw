"""Chain 910: the daily shape of a balancing authority's average CO2 rate, month by month, with the csv module (no pandas, no code of an answer).

    <python> runs\\c910\\ci_shape.py <folder of the tables> <entity, e.g. eia930:CISO> <first month YYYY-MM> <last month YYYY-MM>

For each month: the rows held, the UTC hour of the day with the lowest and with the highest mean rate, those means, and the month's mean.
Reads carbon_intensity_hourly.csv, variable intensity_demand. A shift of the lowest hour from one month to the next by several hours
would point at the timestamps, not at the grid.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, entity, first, last = sys.argv[1:5]
by = {}
retrieved = {}
with open(os.path.join(folder, "carbon_intensity_hourly.csv"), encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    ra = head.index("retrieved_at") if "retrieved_at" in head else None
    for r in rows:
        if r[e] != entity or r[v] != "intensity_demand" or r[x] == "":
            continue
        m = r[t][:7]
        if not first <= m <= last:
            continue
        by.setdefault(m, {}).setdefault(int(r[t][11:13]), []).append(float(r[x]))
        if ra is not None:
            retrieved.setdefault(m, set()).add(r[ra][:10])
for m in sorted(by):
    hours = {h: sum(v) / len(v) for h, v in by[m].items()}
    n = sum(len(v) for v in by[m].values())
    lo, hi = min(hours, key=hours.get), max(hours, key=hours.get)
    mean = sum(sum(v) for v in by[m].values()) / n
    print(f"{m}: rows {n:4d} | lowest {lo:02d}Z {hours[lo]:6.1f} | highest {hi:02d}Z {hours[hi]:6.1f} | mean {mean:6.1f} | read {','.join(sorted(retrieved.get(m, [])))[:32]}")
