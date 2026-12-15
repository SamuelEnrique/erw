"""Chain 910 (session 23071): CAISO's curtailed MWh in a daily window, counted with the csv module alone. caiso_curtailment_intervals,
entity caiso:ISO: a five-minute row (PT5M, MW) counts MW x 5/60 MWh, an hourly row (PT1H, MWh) its value; only values above zero; the
period and the hour of the day on Pacific standard time (UTC-8 all year). Usage: cwin_71_handcheck.py <tables folder>"""
import csv
import datetime as dt
import os
import sys

folder = sys.argv[1]
CASES = [("2024 solar 10-14", ("solar",), dt.datetime(2024, 1, 1), dt.datetime(2025, 1, 1), range(10, 14)),
         ("2025 wind and solar 8-16", ("solar", "wind"), dt.datetime(2025, 1, 1), dt.datetime(2026, 1, 1), range(8, 16)),
         ("2025 wind 18-6", ("wind",), dt.datetime(2025, 1, 1), dt.datetime(2026, 1, 1), list(range(18, 24)) + list(range(0, 6))),
         ("March 2025 solar 9-15", ("solar",), dt.datetime(2025, 3, 1), dt.datetime(2025, 4, 1), range(9, 15))]
sums = {c[0]: [0.0, 0.0, set()] for c in CASES}
with open(os.path.join(folder, "caiso_curtailment_intervals.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:ISO" or r["freq"] not in ("PT5M", "PT1H"):
            continue
        v = float(r["value"]) * (5 / 60 if r["freq"] == "PT5M" else 1)
        if v <= 0:
            continue
        pst = dt.datetime.strptime(r["ts_utc"][:13], "%Y-%m-%dT%H") - dt.timedelta(hours=8)
        fuel = r["variable"].split("_")[1]
        for name, fuels, a, b, hours in CASES:
            if fuel in fuels and a <= pst < b:
                sums[name][1] += v
                if pst.hour in hours:
                    sums[name][0] += v
                    sums[name][2].add(pst.strftime("%Y-%m-%d %H"))
for name, (win, alls, hrs) in sums.items():
    print(f"{name}: window {win:.6f} MWh of {alls:.6f} ({win / alls * 100:.4f}%), window hours with curtailment {len(hrs)}")
