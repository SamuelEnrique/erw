"""Chain 910 (session 23106): ERCOT large loads observed running, the latest report against the last at least 330 days before it, with
the csv module alone.

    <python> runs/c910/hand_106.py <ercot_large_load_status.csv>
"""
import csv
import sys
from datetime import date, timedelta

by = {}
with open(sys.argv[1], encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = float(r["value"])
days = sorted(d for d, v in by.items() if "approved_to_energize_mw" in v and "observed_simultaneous_peak_mw" in v)
last = days[-1]
cut = (date.fromisoformat(last) - timedelta(days=330)).isoformat()
before = [d for d in days if d <= cut][-1]
for d in (before, last):
    v = by[d]
    print(d, "approved", v["approved_to_energize_mw"], "together", v["observed_simultaneous_peak_mw"], "running", v.get("observed_nonsimultaneous_peak_mw"))
print("observed_change", by[last]["observed_nonsimultaneous_peak_mw"] - by[before]["observed_nonsimultaneous_peak_mw"],
      "days", (date.fromisoformat(last) - date.fromisoformat(before)).days)
