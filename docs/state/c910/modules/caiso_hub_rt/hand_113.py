"""Chain 910 (session 23113): a CAISO hub's real-time and day-ahead prices below zero over local-standard-time months, csv module alone.

    <python> runs/c910/hand_113.py <iso_hub_prices_history.csv> <node> <first YYYY-MM> <last YYYY-MM>
"""
import csv
import sys
from datetime import datetime, timedelta

path, node, a, b = sys.argv[1:5]
rt, da, seen = [], [], set()
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:" + node or r["variable"] not in ("lmp_rtm_15m_mean", "lmp_dam") or (r["variable"], r["ts_utc"]) in seen:
            continue
        t = datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - timedelta(hours=8)
        if not a <= t.strftime("%Y-%m") <= b:
            continue
        seen.add((r["variable"], r["ts_utc"]))
        (rt if r["variable"] == "lmp_rtm_15m_mean" else da).append((r["ts_utc"], float(r["value"])))
hours = {}
for ts, v in rt:
    hours.setdefault(ts[:13], []).append(v)
print(node, a, b, "rt", len(rt), "neg", sum(v < 0 for _, v in rt), "hours_any", sum(min(v) < 0 for v in hours.values()),
      "hours_mean", sum(sum(v) / len(v) < 0 for v in hours.values()), "mean", round(sum(v for _, v in rt) / len(rt), 4),
      "da", len(da), "da_neg", sum(v < 0 for _, v in da), "da_mean", round(sum(v for _, v in da) / len(da), 4))
