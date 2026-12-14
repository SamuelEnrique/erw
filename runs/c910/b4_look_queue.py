"""Chain 910, builder 4: the distinct fuel_technology values of ERCOT's active queue rows, with counts and MW (csv module only)."""
import csv
import sys
from collections import defaultdict
from decimal import Decimal

sys.stdout.reconfigure(encoding="utf-8")
path = "C:/Users/lossa/Documents/erw/runs/c910/in/ercot_interconnection_queue.csv"
by = defaultdict(lambda: [0, Decimal(0)])
status = defaultdict(int)
with open(path, encoding="utf-8", newline="") as f:
    rows = csv.reader(x for x in f if not x.startswith("#"))
    head = next(rows)
    i_s, i_f, i_c, i_v = head.index("status"), head.index("fuel_technology"), head.index("capacity_mw"), head.index("vintage")
    vint = set()
    for r in rows:
        status[r[i_s]] += 1
        vint.add(r[i_v])
        if r[i_s] == "active":
            by[r[i_f]][0] += 1
            by[r[i_f]][1] += Decimal(r[i_c] or "0")
print("statuses:", dict(status), "| vintages:", sorted(vint))
for k in sorted(by):
    print(f"{by[k][0]:5d}  {by[k][1]:>12}  {k!r}")
