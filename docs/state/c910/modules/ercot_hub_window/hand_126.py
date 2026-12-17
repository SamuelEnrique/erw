"""Chain 910 (session 23126): an ERCOT hub's mean prices inside a daily window of Central prevailing hours over local days, csv module alone.

    <python> runs/c910/hand_126.py <ercot_all_hub_prices_history.csv> <hub> <first local day> <last local day> <first hour> <end hour>
"""
import csv
import datetime as dt
import sys
from zoneinfo import ZoneInfo

path, hub, a, b, h0, h1 = sys.argv[1:7]
h0, h1 = int(h0), int(h1)
CT = ZoneInfo("America/Chicago")
seen, v = set(), {"spp_dam": [], "spp_rtm": []}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + hub or r["variable"] not in v:
            continue
        k = (r["variable"], r["ts_utc"])
        if k in seen:
            continue
        seen.add(k)
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(CT)
        if a <= t.strftime("%Y-%m-%d") <= b and h0 <= t.hour < h1:
            v[r["variable"]].append(float(r["value"]))
print(hub, a, b, f"{h0}-{h1}", {k: (len(x), round(sum(x) / len(x), 4)) for k, x in v.items()})
