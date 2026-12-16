"""Chain 910 (session 23186): from the two csv files alone, a flat load at an ERCOT hub over a span of UTC hours: its day-ahead bill, its
real-time bill (each hour the mean of its four 15-minute intervals), and its tons of CO2 at ERCOT's hourly demand rate, over the hours that
hold a day-ahead price, a rate and four real-time intervals.

    <python> runs/c910/hand_186.py <ercot_all_hub_prices_history.csv> <carbon_intensity_hourly.csv> <node> <mw> <from YYYY-MM-DD> <to YYYY-MM-DD>
"""
import sys

import pandas as pd

prices, rates, node, mw, a, b = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], sys.argv[6]


def read(path, cols):
    skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
    return pd.read_csv(path, skiprows=skip, usecols=cols, dtype=str)


p = read(prices, ["ts_utc", "value", "market", "node"])
p = p[(p["node"] == node) & (p["ts_utc"] >= a) & (p["ts_utc"] < b)].drop_duplicates(["market", "ts_utc"])
p["v"] = p["value"].astype(float)
dam = p[p["market"] == "ercot_dam"].set_index("ts_utc")["v"]
rt = p[p["market"] == "ercot_rtm"].copy()
rt["hour"] = rt["ts_utc"].str[:13] + ":00:00Z"
rtg = rt.groupby("hour")["v"].agg(["count", "mean"])
c = read(rates, ["entity", "variable", "ts_utc", "value"])
c = c[(c["entity"] == "eia930:ERCO") & (c["variable"] == "intensity_demand") & (c["ts_utc"] >= a) & (c["ts_utc"] < b)].drop_duplicates("ts_utc")
rate = c.set_index("ts_utc")["value"].astype(float)
hours = dam.index.intersection(rate.index)
print("hours with a day-ahead price and a rate", len(hours))
print("day-ahead bill USD", round(float(dam[hours].sum() * mw), 2), "mean", round(float(dam[hours].mean()), 4))
print("tons of CO2", round(float(rate[hours].sum() * mw / 1000), 2))
full = [h for h in hours if h in rtg.index and rtg.loc[h, "count"] == 4]
print("of them with four real-time intervals", len(full))
print("real-time bill USD", round(float(rtg.loc[full, "mean"].sum() * mw), 2), "mean", round(float(rtg.loc[full, "mean"].mean()), 4))
