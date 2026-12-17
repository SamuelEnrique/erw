"""Chain 910 (session 23167): from eia_gas_storage_weekly alone, the Lower 48 working gas in the last report week dated in a month and in the
week 364 days before it.

    <python> runs/c910/hand_167.py <eia_gas_storage_weekly.csv> <YYYY-MM>
"""
import csv
import datetime as dt
import sys

path, month = sys.argv[1], sys.argv[2]
v = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "eia:NW2_EPG0_SWO_R48_BCF" and r["variable"] == "working_gas":
            v[r["ts_utc"][:10]] = float(r["value"])
last = max(k for k in v if k[:7] == month)
before = (dt.date.fromisoformat(last) - dt.timedelta(days=364)).isoformat()
print("last week", last, v[last], "year before", before, v.get(before), "pct", round((v[last] - v[before]) / v[before] * 100, 4))
