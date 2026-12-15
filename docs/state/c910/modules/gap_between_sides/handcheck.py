"""Chain 910 (session 23084): ERCOT hubs' mean day-ahead price over one year, counted with the csv module, no pandas and no code of the answer.

    <python> runs\\c910\\handcheck_hub_year.py <folder of the tables> <year> <hub> [<hub> ...]      (hub as HB_HOUSTON, HB_WEST)

The year in Central prevailing time, as the answer reads it: Central standard time (UTC-6) on 1 January at both ends, so from
<year>-01-01T06:00:00Z to <year+1>-01-01T06:00:00Z. Rows of ercot:<hub>, variable spp_dam (one an hour), one a timestamp.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, year, hubs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
lo, hi = f"{year}-01-01T06:00:00Z", f"{year + 1}-01-01T06:00:00Z"
seen = {h: {} for h in hubs}
with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        h = r[e][len("ercot:"):] if r[e].startswith("ercot:") else None
        if h in seen and r[v] == "spp_dam" and r[x] != "" and lo <= r[t] < hi and r[t] not in seen[h]:
            seen[h][r[t]] = float(r[x])
means = {}
for h in hubs:
    d = seen[h]
    means[h] = sum(d.values()) / len(d)
    print(f"{h} {year}: {len(d)} day-ahead hours, mean USD {means[h]:.4f}")
if len(hubs) == 2:
    a, b = hubs
    print(f"{a} less {b}: USD {means[a] - means[b]:.4f}")
