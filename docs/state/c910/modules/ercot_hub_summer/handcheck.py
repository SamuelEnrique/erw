"""Chain 910 (session 23046): the ERCOT hub answer's summer counted again with the csv module, no pandas and no code of the answer.

    <python> runs\\c910\\summer46_hand.py <folder of the tables>

The mean day-ahead and real-time price at ERCOT's North hub over June, July and August of 2025 and of 2024 in Central prevailing time
(daylight time through the whole season, UTC-5: from 1 June 05:00Z to 1 September 05:00Z), from ercot_all_hub_prices_history.csv:
rows of ercot:HB_NORTH, variable spp_dam (one an hour) and spp_rtm (one a 15-minute interval), one a timestamp.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = os.path.join(sys.argv[1], "ercot_all_hub_prices_history.csv")
seen = {(y, v): {} for y in ("2025", "2024") for v in ("spp_dam", "spp_rtm")}
with open(path, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] != "ercot:HB_NORTH" or r[v] not in ("spp_dam", "spp_rtm") or r[x] == "":
            continue
        for y in ("2025", "2024"):
            if f"{y}-06-01T05:00:00Z" <= r[t] < f"{y}-09-01T05:00:00Z" and r[t] not in seen[(y, r[v])]:
                seen[(y, r[v])][r[t]] = float(r[x])
for y in ("2025", "2024"):
    d, q = seen[(y, "spp_dam")], seen[(y, "spp_rtm")]
    if not d or not q:
        print(f"summer of {y}: day-ahead hours {len(d)}, real-time intervals {len(q)}: not counted")
        continue
    md, mq = sum(d.values()) / len(d), sum(q.values()) / len(q)
    print(f"summer of {y}: {len(d)} of 2208 day-ahead hours, mean USD {md:.4f}; {len(q)} of 8832 real-time intervals, mean USD {mq:.4f}; "
          f"day-ahead less real-time USD {md - mq:.4f}; highest real-time {max(q.values()):.2f}; real-time intervals below zero "
          f"{sum(1 for p in q.values() if p < 0)}")
