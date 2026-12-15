"""Chain 910 (session 23096): ERCOT's approved-to-energize large load, the latest report holding both the approved MW and the simultaneous
peak, against the latest such report at least 330 days before it (the card's own pair), with the csv module alone.

    <python> runs/c910/handcheck_large_load_growth.py <tables folder>
"""
import csv
import datetime as dt
import os
import sys

by = {}
with open(os.path.join(sys.argv[1], "ercot_large_load_status.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] in ("approved_to_energize_mw", "observed_simultaneous_peak_mw"):
            by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = float(r["value"])
days = sorted(d for d, v in by.items() if len(v) == 2)
last = days[-1]
cut = (dt.date.fromisoformat(last) - dt.timedelta(days=330)).isoformat()
before = [d for d in days if d <= cut][-1]
a, b = by[last]["approved_to_energize_mw"], by[before]["approved_to_energize_mw"]
print(f"reports with both figures: {len(days)}")
print(f"latest {last}: {a:,.1f} MW; earlier {before}: {b:,.1f} MW; change {a - b:,.1f} MW ({(a - b) / b * 100:.4f}%), "
      f"{(dt.date.fromisoformat(last) - dt.date.fromisoformat(before)).days} days")
