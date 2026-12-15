"""Chain 910: where the read day of carbon_intensity_hourly's rows changes, and what the rate does there (csv module only).

    <python> runs\\c910\\ci_boundary.py <folder of the tables> <entity> <first day YYYY-MM-DD> <last day YYYY-MM-DD>

For each UTC day in the span: the rows held, the read days of its rows, the day's mean, lowest and highest hourly rate and their UTC hours.
Also prints the table's header lines that name its source and method, and the other variables the entity holds on the first day.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, entity, first, last = sys.argv[1:5]
path = os.path.join(folder, "carbon_intensity_hourly.csv")
with open(path, encoding="utf-8") as f:
    for line in f:
        if not line.startswith("#"):
            break
        if any(w in line for w in ("Source", "Derived", "Method", "Variables", "Shape", "Energy Research", "Never", "License", "vintage", "factor")):
            print(line.rstrip()[:420])
days, others = {}, {}
with open(path, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x, ra = (head.index(c) for c in ("entity", "variable", "ts_utc", "value", "retrieved_at"))
    print("columns:", ",".join(head))
    for r in rows:
        if r[e] != entity or not first <= r[t][:10] <= last:
            continue
        if r[v] != "intensity_demand":
            if r[t][:10] == first:
                others.setdefault(r[v], []).append(r[x])
            continue
        if r[x] == "":
            continue
        days.setdefault(r[t][:10], []).append((int(r[t][11:13]), float(r[x]), r[ra][:10]))
print("other variables on the first day:", {k: len(v) for k, v in others.items()})
for d in sorted(days):
    g = days[d]
    lo, hi = min(g, key=lambda z: z[1]), max(g, key=lambda z: z[1])
    print(f"{d}: rows {len(g):2d} | read {','.join(sorted({z[2] for z in g}))} | mean {sum(z[1] for z in g) / len(g):6.1f} | lowest {lo[0]:02d}Z {lo[1]:6.1f} | highest {hi[0]:02d}Z {hi[1]:6.1f}")
