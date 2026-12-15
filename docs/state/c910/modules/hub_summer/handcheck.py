"""Chain 910 (session 23039): the fifth thirty's gb04 counted again with the csv module, no pandas and no code of the answer.

    <python> runs\\c910\\summer39_hand.py <folder of the tables>

The mean day-ahead price at CAISO's SP15 hub over June, July and August of 2025 and of 2024 in California's local standard
time (UTC-8: from 1 June 08:00Z to 1 September 08:00Z), from iso_hub_prices_history.csv: rows of caiso:TH_SP15_GEN-APND,
variable lmp_dam, one a timestamp.
"""
import csv
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = os.path.join(sys.argv[1], "iso_hub_prices_history.csv")
seen = {"2025": {}, "2024": {}}
with open(path, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    e, v, t, x = (head.index(c) for c in ("entity", "variable", "ts_utc", "value"))
    for r in rows:
        if r[e] != "caiso:TH_SP15_GEN-APND" or r[v] != "lmp_dam" or r[x] == "":
            continue
        for y, by in seen.items():
            if f"{y}-06-01T08:00:00Z" <= r[t] < f"{y}-09-01T08:00:00Z" and r[t] not in by:
                by[r[t]] = float(r[x])
means = {}
for y, by in seen.items():
    if not by:
        print(f"summer of {y}: no hours held")
        continue
    means[y] = sum(by.values()) / len(by)
    print(f"summer of {y}: {len(by)} of 2208 hours, mean USD {means[y]:.4f} per MWh, {sum(1 for p in by.values() if p < 0)} hours below zero, "
          f"highest {max(by.values()):.2f}, lowest {min(by.values()):.2f}")
if len(means) == 2:
    print(f"2025 less 2024: USD {means['2025'] - means['2024']:.4f} per MWh")
