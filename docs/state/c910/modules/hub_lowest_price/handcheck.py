"""Chain 910 (session 23087): an ERCOT hub's lowest day-ahead hour and lowest real-time 15-minute interval over one year, with the csv module
only, no pandas and no code of the answer.

    <python> runs\\c910\\handcheck_hub_year_min.py <folder of the tables> <hub> <year>      (hub as HB_SOUTH)

The year in Central prevailing time, as the answer reads it: from <year>-01-01T06:00:00Z to <year+1>-01-01T06:00:00Z. A tie goes to the
earliest timestamp. Times are printed in UTC; Central is UTC-6 in standard time and UTC-5 in daylight time.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, hub, year = sys.argv[1], sys.argv[2], int(sys.argv[3])
lo, hi = f"{year}-01-01T06:00:00Z", f"{year + 1}-01-01T06:00:00Z"
seen = {"spp_dam": {}, "spp_rtm": {}}
with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] == "ercot:" + hub and r[v] in seen and r[x] != "" and lo <= r[t] < hi and r[t] not in seen[r[v]]:
            seen[r[v]][r[t]] = float(r[x])
for var, d in seen.items():
    low = min(d.values())
    first = min(ts for ts, p in d.items() if p == low)
    ties = sum(1 for p in d.values() if p == low)
    print(f"{hub} {year} {var}: {len(d)} rows, lowest USD {low:.4f} at {first} UTC ({ties} rows at that price); highest USD {max(d.values()):.4f}")
