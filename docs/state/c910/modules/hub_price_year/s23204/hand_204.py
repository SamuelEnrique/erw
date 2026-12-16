"""Chain 910 (session 23204): from iso_hub_prices_history alone (a CAISO hub's rows), a year's day-ahead hours below zero, its highest and
lowest hour and its mean. The year is read on California's standard time (UTC-8), as the answer reads it.

    <python> runs/c910/hand_204.py <iso_hub_prices_history.csv> <entity> <YYYY>
"""
import sys

import pandas as pd

path, ent, year = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
parts = []
for ch in pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], chunksize=500000):
    parts.append(ch[(ch["entity"] == ent) & (ch["variable"] == "lmp_dam")])
d = pd.concat(parts).drop_duplicates("ts_utc")
d["pst"] = pd.to_datetime(d["ts_utc"], utc=True) - pd.Timedelta(hours=8)
d = d[d["pst"].dt.year == int(year)]
v = d["value"].astype(float)
print(ent, year, "hours", len(d), "below zero", int((v < 0).sum()), "max", v.max(), "min", v.min(), "mean", round(v.mean(), 4))
