"""Chain 910 (session 23122): a CAISO hub's real-time and day-ahead prices inside a daily window of standard-time hours, csv module alone.

    <python> runs/c910/hand_122.py <iso_hub_prices_history.csv> <node> <first local day> <day after the last> <first hour> <end hour>
"""
import csv
import datetime as dt
import sys

path, node, a, b, h0, h1 = sys.argv[1:7]
h0, h1 = int(h0), int(h1)
seen = set()
rt, da = [], []
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:" + node or r["variable"] not in ("lmp_rtm_15m_mean", "lmp_dam"):
            continue
        key = (r["variable"], r["ts_utc"])
        if key in seen:
            continue
        seen.add(key)
        t = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=8)
        if a <= t.strftime("%Y-%m-%d") < b and h0 <= t.hour < h1:
            (rt if r["variable"] == "lmp_rtm_15m_mean" else da).append(float(r["value"]))
print(node, a, b, f"{h0}-{h1}", "rt", len(rt), f"{sum(rt) / len(rt):.4f}", "neg", sum(1 for v in rt if v < 0),
      "da", len(da), f"{sum(da) / len(da):.4f}", "neg", sum(1 for v in da if v < 0))
