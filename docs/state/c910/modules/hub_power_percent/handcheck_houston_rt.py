"""Chain 910 (session 23100): the mean real-time price at ERCOT's Houston hub over 2025 and over 2023 (years in Central time, as the answer
reads them), with the csv, datetime and zoneinfo modules alone from ercot_all_hub_prices_history (no pandas, no code of the answer). A
row repeated with the same variable and timestamp is counted once, as the answer drops duplicates.

    <python> runs/c910/handcheck_houston_rt.py <tables folder>
"""
import csv
import datetime as dt
import os
import sys
from zoneinfo import ZoneInfo

CT = ZoneInfo("America/Chicago")
seen, sums = set(), {}
with open(os.path.join(sys.argv[1], "ercot_all_hub_prices_history.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:HB_HOUSTON" or r["variable"] != "spp_rtm" or (r["ts_utc"]) in seen:
            continue
        seen.add(r["ts_utc"])
        y = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(CT).year
        if y in (2023, 2025):
            s = sums.setdefault(y, [0.0, 0])
            s[0] += float(r["value"])
            s[1] += 1
for y in sorted(sums):
    print(f"Houston hub real-time {y}: {sums[y][1]} intervals, mean {sums[y][0] / sums[y][1]:.6f}")
a, b = (sums[y][0] / sums[y][1] for y in (2025, 2023))
print(f"2025 against 2023: {a - b:.6f} USD per MWh, {(a - b) / b * 100:.4f}%")
