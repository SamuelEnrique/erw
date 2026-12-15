"""Chain 910 (find C910-F9): the raw EIA-930 rows behind one balancing authority's CO2 rate, on days named (csv module only).

    <python> runs\\c910\\ci_raw.py <folder of the tables> <entity, e.g. eia930:CISO> <day YYYY-MM-DD> [<day> ...]

First: the header lines and the variables of eia930_all_emissions, eia930_all_generation and eia930_all_demand for the entity (one count
a variable over the days named). Then, for each day and UTC hour: every emissions variable and every generation variable as the tables
hold them, and demand. Nothing is computed but a count; the reader sets the columns beside each other.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, entity, days = sys.argv[1], sys.argv[2], set(sys.argv[3:])
got, names = {}, {}
for table in ("eia930_all_emissions", "eia930_all_generation", "eia930_all_demand"):
    path = os.path.join(folder, table + ".csv")
    with open(path, encoding="utf-8") as f:
        k = 0
        for line in f:
            if not line.startswith("#"):
                break
            if k < 6:
                print(f"{table} header: {line.rstrip()[:300]}")
            k += 1
    with open(path, encoding="utf-8", newline="") as f:
        rows = csv.reader(line for line in f if not line.startswith("#"))
        head = next(rows)
        e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
        for r in rows:
            if r[e] != entity or r[t][:10] not in days:
                continue
            key = table.split("_")[-1][:3] + ":" + r[v]
            names[key] = names.get(key, 0) + 1
            got.setdefault(r[t], {})[key] = r[x]
print("variables and rows over the days named:", dict(sorted(names.items())))
cols = sorted(names)
print("ts_utc | " + " | ".join(cols))
for ts in sorted(got):
    print(ts[:16] + " | " + " | ".join(str(got[ts].get(c, ""))[:9] for c in cols))
