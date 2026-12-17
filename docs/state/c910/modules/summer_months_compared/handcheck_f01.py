"""Chain 910 (session 23085): an ERCOT hub's mean real-time price over one year, counted with the csv module, no pandas and no code of the answer.

    <python> runs\\c910\\handcheck_hub_year_rt.py <folder of the tables> <hub> <year> [<year> ...]      (hub as HB_NORTH)

Each year in Central prevailing time, as the answer reads it: from <year>-01-01T06:00:00Z to <year+1>-01-01T06:00:00Z (Central standard
time, UTC-6, on 1 January at both ends). Rows of ercot:<hub>, variable spp_rtm (one a 15-minute interval), one a timestamp.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, hub, years = sys.argv[1], sys.argv[2], [int(y) for y in sys.argv[3:]]
seen = {y: {} for y in years}
with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] != "ercot:" + hub or r[v] != "spp_rtm" or r[x] == "":
            continue
        for y in years:
            if f"{y}-01-01T06:00:00Z" <= r[t] < f"{y + 1}-01-01T06:00:00Z" and r[t] not in seen[y]:
                seen[y][r[t]] = float(r[x])
for y in years:
    q = seen[y]
    print(f"{hub} {y}: {len(q)} real-time intervals, mean USD {sum(q.values()) / len(q):.4f}")
