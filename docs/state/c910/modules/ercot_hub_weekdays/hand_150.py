"""Chain 910 (session 23150): from ercot_all_hub_prices_history alone, one hub's day-ahead and real-time means over a span of Central
prevailing dates, on weekdays or weekends, with an optional clock window [h0, h1) of hours beginning.

    <python> runs/c910/hand_150.py <ercot_all_hub_prices_history.csv> <HB_...> <first date> <last date> <weekdays|weekends|all> <h0> <h1>
"""
import csv
import datetime as dt
import sys
from zoneinfo import ZoneInfo

path, node, first, last, days, h0, h1 = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
tz = ZoneInfo("America/Chicago")
a, b = dt.date.fromisoformat(first), dt.date.fromisoformat(last)
s = {"ercot_dam": [], "ercot_rtm": []}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["node"] != node or r["market"] not in s or not r["ts_utc"].startswith(("2025", "2026")):
            continue
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(tz)
        if not a <= t.date() <= b or not h0 <= t.hour < h1:
            continue
        wd = t.weekday() < 5
        if (days == "weekdays" and not wd) or (days == "weekends" and wd):
            continue
        s[r["market"]].append(float(r["value"]))
for k, v in s.items():
    print(node, first, last, days, h0, h1, k, "count", len(v), "mean", round(sum(v) / len(v), 6))
