"""Chain 910 (session 23092): a CAISO hub's day-ahead price by month of a year, counted with the csv module, no pandas and no code of the
answer. Months of California's local standard time (UTC-8 all year), as the answer reads them; one value an hour (the first row of an
hour is kept, as the answer drops a repeated hour). Only the named hub's rows are kept; no other publisher's row is read past its entity.

    <python> runs/c910/handcheck_caiso_hub_months.py <folder of the tables> <hub, as TH_SP15_GEN-APND> <year>
"""
import calendar
import csv
import datetime as dt
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
folder, hub, year = sys.argv[1], sys.argv[2], int(sys.argv[3])
ent = "caiso:" + hub
seen = {}
with open(os.path.join(folder, "iso_hub_prices_history.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != ent or r["variable"] != "lmp_dam" or r["value"] == "":
            continue
        local = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=8)
        if local.year == year and local not in seen:
            seen[local] = float(r["value"])
months = {}
for t, v in seen.items():
    s, c, neg = months.get(t.month, (0.0, 0, 0))
    months[t.month] = (s + v, c + 1, neg + (1 if v < 0 else 0))
print(f"{hub} {year}: {len(seen)} hours held, mean USD {sum(seen.values()) / len(seen):.4f}")
for m in sorted(months):
    s, c, neg = months[m]
    need = calendar.monthrange(year, m)[1] * 24
    print(f"{year}-{m:02d}: {c} of {need} hours, mean USD {s / c:.4f}, hours below zero {neg}{'' if c >= 0.99 * need else ' (not ranked)'}")
ranked = {m: months[m] for m in months if months[m][1] >= 0.99 * calendar.monthrange(year, m)[1] * 24}
lo = min(ranked, key=lambda m: ranked[m][0] / ranked[m][1])
hi = max(ranked, key=lambda m: ranked[m][0] / ranked[m][1])
ng = max(ranked, key=lambda m: ranked[m][2])
print(f"lowest month {year}-{lo:02d} USD {ranked[lo][0] / ranked[lo][1]:.4f}; highest {year}-{hi:02d} USD {ranked[hi][0] / ranked[hi][1]:.4f}; "
      f"most hours below zero {year}-{ng:02d} ({ranked[ng][2]}); months ranked {len(ranked)}")
