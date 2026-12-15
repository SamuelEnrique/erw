"""Chain 910 (session 23125): an ERCOT hub's mean day-ahead and real-time price between two UTC instants, csv module alone.

    <python> runs/c910/hand_125.py <ercot_all_hub_prices_history.csv> <hub> <from UTC 'YYYY-MM-DDTHH'> <to UTC, excluded>
Central daylight time is UTC-5: 1 July 00:00 Central is 05:00 UTC; Central standard time is UTC-6.
"""
import csv
import sys

path, hub, a, b = sys.argv[1:5]
seen, v = set(), {"spp_dam": [], "spp_rtm": []}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + hub or r["variable"] not in v:
            continue
        k = (r["variable"], r["ts_utc"])
        if k in seen:
            continue
        seen.add(k)
        if a <= r["ts_utc"][:13] < b:
            v[r["variable"]].append(float(r["value"]))
print(hub, a, b, {k: (len(x), round(sum(x) / len(x), 4)) for k, x in v.items()})
