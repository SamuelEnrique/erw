"""Chain 910 (session 23203): from ercot_all_hub_prices_history alone, a hub's mean real-time price by clock hour (Central, daylight time as
the clock shows it) over a month: the highest and the lowest hour.

    <python> runs/c910/hand_203.py <ercot_all_hub_prices_history.csv> <entity> <YYYY-MM>
"""
import sys

import pandas as pd

path, ent, key = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
rows = []
for ch in pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], chunksize=500000):
    rows.append(ch[(ch["entity"] == ent) & (ch["variable"] == "spp_rtm")])
d = pd.concat(rows).drop_duplicates("ts_utc")
d["local"] = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago")
d = d[d["local"].dt.strftime("%Y-%m") == key]
d["hour"] = d["local"].dt.hour
d["day"] = d["local"].dt.strftime("%Y-%m-%d")
by_day = d.groupby(["day", "hour"])["value"].mean().reset_index()      # each day's hour: the mean of its intervals
h = by_day.groupby("hour")["value"].mean()
print(ent, key, "intervals", len(d), "days", d["day"].nunique(), "high hour", h.idxmax(), round(h.max(), 4), "low hour", h.idxmin(), round(h.min(), 4))
print("interval mean by hour (no day step):", round(d.groupby("hour")["value"].mean().max(), 4))
