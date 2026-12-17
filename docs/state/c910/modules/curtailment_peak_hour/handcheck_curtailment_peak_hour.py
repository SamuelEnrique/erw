"""Chain 910 (session 23094): CAISO's curtailed MWh by hour of the day, counted with the csv module alone (no pandas, no code of the
answer). caiso_curtailment_intervals, entity caiso:ISO: a five-minute row (PT5M, MW) counts MW x 5/60 MWh, an hourly row (PT1H, MWh) its
value; only values above zero; the period and the hour of the day on Pacific standard time (UTC-8 all year). For each case: the hour of the
day with the most MWh (the earliest of those level), its MWh and share, and the hour with the fewest.

    <python> runs/c910/handcheck_curtailment_peak_hour.py <tables folder>
"""
import csv
import datetime as dt
import os
import sys

folder = sys.argv[1]
CASES = [("2024 solar", ("solar",), dt.datetime(2024, 1, 1), dt.datetime(2025, 1, 1)),
         ("2025 wind and solar", ("solar", "wind"), dt.datetime(2025, 1, 1), dt.datetime(2026, 1, 1)),
         ("May 2024 solar", ("solar",), dt.datetime(2024, 5, 1), dt.datetime(2024, 6, 1))]
sums = {c[0]: [0.0] * 24 for c in CASES}
with open(os.path.join(folder, "caiso_curtailment_intervals.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:ISO" or r["freq"] not in ("PT5M", "PT1H"):
            continue
        v = float(r["value"]) * (5 / 60 if r["freq"] == "PT5M" else 1)
        if v <= 0:
            continue
        pst = dt.datetime.strptime(r["ts_utc"][:13], "%Y-%m-%dT%H") - dt.timedelta(hours=8)
        fuel = r["variable"].split("_")[1]
        for name, fuels, a, b in CASES:
            if fuel in fuels and a <= pst < b:
                sums[name][pst.hour] += v
for name, by in sums.items():
    total = sum(by)
    top = max(range(24), key=lambda h: (round(by[h], 6), -h))
    low = min(range(24), key=lambda h: (round(by[h], 6), h))
    level = sum(1 for h in range(24) if round(by[h], 6) == round(by[low], 6))
    print(f"{name}: all {total:.6f} MWh; most in the hour from {top:02d}:00, {by[top]:.6f} MWh ({by[top] / total * 100:.4f}%); "
          f"fewest in the hour from {low:02d}:00, {by[low]:.6f} MWh ({level} hours level)")
