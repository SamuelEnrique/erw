"""Chain 910 (session 23105): working gas over the last N report weeks, with the csv module alone.

    <python> runs/c910/hand_105.py <eia_gas_storage_weekly.csv> <entity> <weeks>
"""
import csv
import sys
from datetime import date, timedelta

path, ent, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
by = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == ent and r["variable"] == "working_gas":
            by[r["ts_utc"][:10]] = float(r["value"])
last = max(by)
first = (date.fromisoformat(last) - timedelta(days=7 * k)).isoformat()
prev = (date.fromisoformat(last) - timedelta(days=7)).isoformat()
print(ent, "latest", last, by[last], "start", first, by[first], "span_change", by[last] - by[first], "week_change", by[last] - by[prev])
