"""Chain 910 (session 23098): the mean spot price over a span of months and over the same months a year before, with the csv module alone
from eia_fuel_spot_prices (no pandas, no code of the answer).

    <python> runs/c910/handcheck_spot_span.py <tables folder>
"""
import csv
import os
import sys

CASES = [("Henry Hub, Dec 2024 to Feb 2025", "eia:henry_hub", "2024-12-01", "2025-02-28"),
         ("Henry Hub, Dec 2023 to Feb 2024", "eia:henry_hub", "2023-12-01", "2024-02-29"),
         ("WTI, Mar to May 2025", "eia:wti_cushing", "2025-03-01", "2025-05-31"),
         ("WTI, Mar to May 2024", "eia:wti_cushing", "2024-03-01", "2024-05-31"),
         ("Henry Hub, Oct 2025 to Mar 2026", "eia:henry_hub", "2025-10-01", "2026-03-31"),
         ("Henry Hub, Oct 2024 to Mar 2025", "eia:henry_hub", "2024-10-01", "2025-03-31")]
vals = {c[0]: [] for c in CASES}
with open(os.path.join(sys.argv[1], "eia_fuel_spot_prices.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] != "spot_price" or not r["value"]:
            continue
        for name, ent, a, b in CASES:
            if r["entity"] == ent and a <= r["ts_utc"][:10] <= b:
                vals[name].append(float(r["value"]))
for name, v in vals.items():
    print(f"{name}: {len(v)} trading days, mean {sum(v) / len(v):.6f}, high {max(v)}, low {min(v)}")
for a, b in ((0, 1), (2, 3), (4, 5)):
    ma, mb = (sum(vals[CASES[k][0]]) / len(vals[CASES[k][0]]) for k in (a, b))
    print(f"{CASES[a][0]} against {CASES[b][0]}: {(ma - mb) / mb * 100:.4f}%")
