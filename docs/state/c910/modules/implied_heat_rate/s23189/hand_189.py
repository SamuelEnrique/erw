"""Chain 910 (session 23189): from the two csv files alone, an ERCOT hub's implied heat rate by month of a year: each whole Central operating
day's day-ahead mean over Henry Hub's spot price of that day, else of the newest trading day up to 4 days before; each month the mean of its
daily values.

    <python> runs/c910/hand_189.py <ercot_all_hub_prices_history.csv> <eia_fuel_spot_prices.csv> <node> <year>
"""
import datetime as dt
import sys

import pandas as pd

prices, spots, node, year = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])


def read(path):
    skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
    return pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str)


d = read(prices)
d = d[(d["entity"] == "ercot:" + node) & (d["variable"] == "spp_dam")].drop_duplicates("ts_utc").copy()
t = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago")
d["day"], d["v"] = t.dt.date, d["value"].astype(float)
g = read(spots)
g = g[(g["entity"] == "eia:henry_hub") & (g["variable"] == "spot_price")]
gas = {dt.date.fromisoformat(x[:10]): float(v) for x, v in zip(g["ts_utc"], g["value"])}
rates = {}
for day, z in d.groupby("day"):
    if day.year != year:
        continue
    hours = int((pd.Timestamp(day + dt.timedelta(days=1), tz="America/Chicago") - pd.Timestamp(day, tz="America/Chicago")) / pd.Timedelta(hours=1))
    cands = [x for x in gas if day - dt.timedelta(days=4) <= x <= day]
    if len(z) == hours and cands and gas[max(cands)] > 0:
        rates[day] = z["v"].mean() / gas[max(cands)]
s = pd.Series(rates)
m = s.groupby([k.strftime("%Y-%m") for k in s.index]).agg(["mean", "size"])
print("days", len(s), "year mean", round(s.mean(), 6))
for k, r in m.iterrows():
    print(k, round(r["mean"], 6), int(r["size"]))
print("highest", m["mean"].idxmax(), "lowest", m["mean"].idxmin())
