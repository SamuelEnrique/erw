"""Chain 910 (session 23181): from ercot_all_hub_prices_history alone, the Central days of a year on which a hub's price was above a level in
at least one interval, for each variable the hub holds, and the days held.

    <python> runs/c910/hand_181.py <ercot_all_hub_prices_history.csv> <HB_ name> <year> <level>
"""
import sys

import pandas as pd

path, hub, year, level = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
d = d[d["entity"].str.endswith(":" + hub)].drop_duplicates(["entity", "variable", "ts_utc"])
d["day"] = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago").dt.strftime("%Y-%m-%d")
d = d[d["day"].str[:4] == year]
d["v"] = d["value"].astype(float)
for var, g in d.groupby("variable"):
    days = sorted(g.loc[g["v"] > level, "day"].unique())
    print(var, "days held", g["day"].nunique(), "intervals", len(g), "days above", len(days), days)
