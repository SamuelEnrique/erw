"""Chain 910 (session 23123): ERCOT hub hours whose day-ahead price was above a level and whose real-time price was below zero, csv alone.

    <python> runs/c910/hand_123.py <ercot_all_hub_prices_history.csv> <hub> <first UTC hour> <UTC hour after the last> <level>
Hours are keyed by their UTC hour (Central offsets are whole hours). The Central year 2025 runs 2025-01-01T06 to 2026-01-01T06 UTC.
"""
import csv
import sys

path, hub, a, b, x = sys.argv[1:6]
x = float(x)
seen, dam, rt = set(), {}, {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:" + hub or r["variable"] not in ("spp_dam", "spp_rtm"):
            continue
        k = (r["variable"], r["ts_utc"])
        if k in seen:
            continue
        seen.add(k)
        h = r["ts_utc"][:13]
        if not a <= h < b:
            continue
        if r["variable"] == "spp_dam":
            dam[h] = float(r["value"])
        else:
            rt.setdefault(h, []).append(float(r["value"]))
up = {h for h, v in dam.items() if v > x}
mean_neg = sum(1 for h in up if h in rt and sum(rt[h]) / len(rt[h]) < 0)
any_neg = sum(1 for h in up if h in rt and min(rt[h]) < 0)
print(hub, a, b, "dam hours", len(dam), "above", x, len(up), "joint mean<0", mean_neg, "joint any<0", any_neg)
