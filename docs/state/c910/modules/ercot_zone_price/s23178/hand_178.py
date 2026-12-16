"""Chain 910 (session 23178): from ercot_zone_prices_history alone, the plain mean of each named load zone's prices over one operating year on
Central time, with the count of intervals.

    <python> runs/c910/hand_178.py <ercot_zone_prices_history.csv> <spp_rtm|spp_dam> <year> <zone> [<zone> ...]
"""
import sys

import pandas as pd

path, var, year, zones = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
d = d[d["variable"] == var].drop_duplicates(["entity", "ts_utc"])
d["year"] = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago").dt.year.astype(str)
d = d[d["year"] == year]
means = {}
for z in zones:
    v = d.loc[d["entity"].str.endswith(":" + z), "value"].astype(float)
    means[z] = v.mean()
    print(z, len(v), round(v.mean(), 6))
print("apart", round(max(means.values()) - min(means.values()), 6))
