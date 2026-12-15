"""Chain 910 (session 23146): an ERCOT hub's day-ahead and real-time price over a Central year or month, weighted by ERCOT's system-wide
solar or wind output in each hour (ercot_wind_solar_output_hourly, hour starts in UTC; an interval takes its hour's output); csv alone.

    <python> runs/c910/hand_146.py <ercot_all_hub_prices_history.csv> <ercot_wind_solar_output_hourly.csv> <HB_...> <YYYY or YYYY-MM> <solar|wind>
"""
import csv
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

prices, out, node, per, fuel = sys.argv[1:6]
CT = ZoneInfo("America/Chicago")
mw = {}
with open(out, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "ercot:system" and r["variable"] == f"{fuel}_generation_mw":
            mw[r["ts_utc"][:13]] = float(r["value"])
acc = {"spp_dam": [0.0, 0.0, 0.0, 0], "spp_rtm": [0.0, 0.0, 0.0, 0]}
with open(prices, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["node"] != node or r["variable"] not in acc:
            continue
        t = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        if not t.astimezone(CT).strftime("%Y-%m").startswith(per):
            continue
        w = mw.get(r["ts_utc"][:13])
        if w is None:
            continue
        v = float(r["value"])
        a = acc[r["variable"]]
        a[0] += v * w
        a[1] += w
        a[2] += v
        a[3] += 1
for k, (pw, sw, sp, n) in acc.items():
    print(node, per, fuel, k, "count", n, "weighted", round(pw / sw, 6), "plain", round(sp / n, 6))
