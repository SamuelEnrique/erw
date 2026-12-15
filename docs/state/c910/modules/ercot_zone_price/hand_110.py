"""Chain 910 (session 23110): each ERCOT load zone's mean price over a Central year, with the csv module alone.

    <python> runs/c910/hand_110.py <ercot_zone_prices_history.csv> <spp_dam|spp_rtm> <year>
"""
import csv
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

path, var, year = sys.argv[1], sys.argv[2], int(sys.argv[3])
tz = ZoneInfo("America/Chicago")
acc, seen = {}, set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] != var or (r["entity"], r["ts_utc"]) in seen:
            continue
        t = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(tz)
        if t.year != year:
            continue
        seen.add((r["entity"], r["ts_utc"]))
        s, c = acc.get(r["entity"], (0.0, 0))
        acc[r["entity"]] = (s + float(r["value"]), c + 1)
for e, (s, c) in sorted(acc.items(), key=lambda x: -x[1][0] / x[1][1]):
    print(e, c, round(s / c, 6))
