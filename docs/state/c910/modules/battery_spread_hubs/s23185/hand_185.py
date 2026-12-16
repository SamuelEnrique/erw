"""Chain 910 (session 23185): from ercot_all_hub_prices_history alone, each hub's mean daily gap between its dearest and cheapest day-ahead
hour in a month, over the days of the month on which every hub holds at least 23 hours (Central prevailing days).

    <python> runs/c910/hand_185.py <ercot_all_hub_prices_history.csv> <YYYY-MM> [<YYYY-MM> ...]
"""
import sys

import pandas as pd

HUBS = ["HB_NORTH", "HB_HOUSTON", "HB_SOUTH", "HB_WEST"]
path, months = sys.argv[1], sys.argv[2:]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["ts_utc", "value", "market", "node"], dtype=str)
d = d[(d["market"] == "ercot_dam") & d["node"].isin(HUBS)].drop_duplicates(["node", "ts_utc"]).copy()
t = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago")
d["day"], d["month"], d["v"] = t.dt.strftime("%Y-%m-%d"), t.dt.strftime("%Y-%m"), d["value"].astype(float)
for m in months:
    x = d[d["month"] == m]
    per = x.groupby(["day", "node"]).size().unstack("node")
    days = [k for k in per.index if all(per.loc[k].get(h, 0) >= 23 for h in HUBS)]
    x = x[x["day"].isin(days)]
    gap = x.groupby(["node", "day"])["v"].agg(lambda s: s.max() - s.min()).groupby("node").mean()
    print(m, "days", len(days), {h: round(gap[h], 4) for h in HUBS})
