"""Chain 910 (session 23095): curtailed MWh over a span of months, summed with the csv module alone from iso_curtailment_monthly (no pandas,
no code of the answer).

    <python> runs/c910/handcheck_curtailment_month_span.py <tables folder>
"""
import csv
import os
import sys

CASES = [("CAISO solar March to May 2025", "caiso:ISO", ("solar",), ("2025-03", "2025-04", "2025-05")),
         ("CAISO solar March to May 2024", "caiso:ISO", ("solar",), ("2024-03", "2024-04", "2024-05")),
         ("CAISO wind and solar December 2024 to February 2025", "caiso:ISO", ("solar", "wind"), ("2024-12", "2025-01", "2025-02")),
         ("CAISO wind and solar December 2023 to February 2024", "caiso:ISO", ("solar", "wind"), ("2023-12", "2024-01", "2024-02")),
         ("SPP wind June to August 2025", "spp:SPP", ("wind",), ("2025-06", "2025-07", "2025-08")),
         ("SPP wind June to August 2024", "spp:SPP", ("wind",), ("2024-06", "2024-07", "2024-08"))]
sums = {c[0]: [0.0, 0] for c in CASES}
with open(os.path.join(sys.argv[1], "iso_curtailment_monthly.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        for name, ent, fuels, months in CASES:
            if r["entity"] == ent and r["variable"] in [f"curtailed_{x}_mwh" for x in fuels] and r["ts_utc"][:7] in months:
                sums[name][0] += float(r["value"])
                sums[name][1] += 1
for name, (v, rows) in sums.items():
    print(f"{name}: {v:,.3f} MWh from {rows} rows")
