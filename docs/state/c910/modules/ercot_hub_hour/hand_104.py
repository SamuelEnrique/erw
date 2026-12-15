"""Chain 910 (session 23104): an ERCOT hub's mean prices by Central clock hour over a span, with the csv module alone.

    <python> runs/c910/hand_104.py <ercot_all_hub_prices_history.csv> <node> <first local day YYYY-MM-DD> <day after the last>
"""
import csv
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

path, node, a, b = sys.argv[1:5]
tz = ZoneInfo("America/Chicago")
sums = {}
days = set()
seen = set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + node or r["variable"] not in ("spp_dam", "spp_rtm"):
            continue
        key = (r["variable"], r["ts_utc"])
        if key in seen:
            continue
        t = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(tz)
        day = t.strftime("%Y-%m-%d")
        if not (a <= day < b):
            continue
        seen.add(key)
        s, c = sums.get((r["variable"], t.hour), (0.0, 0))
        sums[(r["variable"], t.hour)] = (s + float(r["value"]), c + 1)
        if r["variable"] == "spp_dam":
            days.add(day)
mean = {k: s / c for k, (s, c) in sums.items()}
out = {}
for h in range(24):
    d, rt = mean[("spp_dam", h)], mean[("spp_rtm", h)]
    print(f"{h:02d} dam={d:.4f} rtm={rt:.4f} gap={d - rt:.4f} n_dam={sums[('spp_dam', h)][1]} n_rtm={sums[('spp_rtm', h)][1]}")
for name, f in (("dam", lambda h: mean[("spp_dam", h)]), ("rtm", lambda h: mean[("spp_rtm", h)]), ("gap", lambda h: mean[("spp_dam", h)] - mean[("spp_rtm", h)])):
    hi = max(range(24), key=f)
    lo = min(range(24), key=f)
    print(f"{name} high {hi:02d} {f(hi):.4f} low {lo:02d} {f(lo):.4f}")
print("days", len(days))
