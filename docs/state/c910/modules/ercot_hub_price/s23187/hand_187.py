"""Chain 910 (session 23187): from ercot_all_hub_prices_history alone, a hub's real-time 15-minute intervals and day-ahead hours below zero
in a year of Central prevailing time, and their shares.

    <python> runs/c910/hand_187.py <ercot_all_hub_prices_history.csv> <node> <year>
"""
import sys

import pandas as pd

path, node, year = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["ts_utc", "value", "market", "node"], dtype=str)
d = d[d["node"] == node].drop_duplicates(["market", "ts_utc"]).copy()
t = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago")
d = d[t.dt.year == int(year)]
d["v"] = d["value"].astype(float)
for market in ("ercot_rtm", "ercot_dam"):
    x = d[d["market"] == market]["v"]
    print(market, "held", len(x), "below zero", int((x < 0).sum()), "share pct", round(100.0 * (x < 0).sum() / len(x), 4))
