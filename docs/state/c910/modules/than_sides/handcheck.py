"""Chain 910 (session 23036): the fifth thirty's ga01 counted again with the csv module, no pandas and no code of the answer.

    <python> runs\\c910\\than36_hand.py <folder of the tables>

The mean day-ahead price of 2025 (Central time: 2025-01-01T06:00Z to 2026-01-01T06:00Z, both of them standard time) at
ERCOT's West and North hubs, from ercot_all_hub_prices_history.csv: rows of variable spp_dam, one a timestamp.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = os.path.join(sys.argv[1], "ercot_all_hub_prices_history.csv")
LO, HI = "2025-01-01T06:00:00Z", "2026-01-01T06:00:00Z"
seen = {"ercot:HB_WEST": {}, "ercot:HB_NORTH": {}}
with open(path, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] in seen and r[v] == "spp_dam" and LO <= r[t] < HI and r[x] != "" and r[t] not in seen[r[e]]:
            seen[r[e]][r[t]] = float(r[x])
means = {}
for hub, by in seen.items():
    means[hub] = sum(by.values()) / len(by)
    print(f"{hub}: {len(by)} day-ahead hours of 2025, mean USD {means[hub]:.4f} per MWh")
print(f"West less North: USD {means['ercot:HB_WEST'] - means['ercot:HB_NORTH']:.4f} per MWh")
