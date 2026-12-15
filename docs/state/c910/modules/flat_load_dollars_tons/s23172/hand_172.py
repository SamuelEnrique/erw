"""Chain 910 (session 23172): from the csv files alone, a load of MW drawing only in the Central standard-time hours 20:00 to 05:59 of the days of
2025: the hours that hold ERCOT North's day-ahead price (the history, then the daily table for an hour it lacks) and EIA's hourly CO2 rate for
ERCOT, and over them the day-ahead and real-time (the mean of the hour's four 15-minute intervals) dollars and the tons.

    <python> runs/c910/hand_172.py <tables folder> <mw>
"""
import os
import sys

import pandas as pd

folder, mw = sys.argv[1], float(sys.argv[2])


def read(name):
    return pd.read_csv(os.path.join(folder, name + ".csv"), comment="#", dtype=str)


hist = read("ercot_all_hub_prices_history")
north = hist[hist["node"] == "HB_NORTH"]
dam = north[(north["market"] == "ercot_dam") & north["ts_utc"].str.endswith(":00:00Z")].drop_duplicates("ts_utc").set_index("ts_utc")["value"]
daily = read("iso_dam_hub_prices")
daily = daily[(daily["market"] == "ercot_dam") & (daily["node"] == "HB_NORTH") & daily["ts_utc"].str.endswith(":00:00Z")]
daily = daily.drop_duplicates("ts_utc").set_index("ts_utc")["value"]
dam = pd.concat([dam, daily[~daily.index.isin(dam.index)]]).astype(float)
ci = read("carbon_intensity_hourly")
ci = ci[(ci["entity"] == "eia930:ERCO") & (ci["variable"] == "intensity_demand") & ci["value"].notna() & (ci["value"] != "")]
ci = ci.drop_duplicates("ts_utc", keep="last").set_index("ts_utc")["value"].astype(float)
rt = north[north["market"] == "ercot_rtm"].copy()
rt["hour"] = rt["ts_utc"].str[:13] + ":00:00Z"
rt = rt.groupby("hour")["value"].agg(lambda v: (len(v), v.astype(float).sum()))

utc = pd.date_range("2025-01-01 06:00", "2026-01-01 05:00", freq="h")      # the Central standard-time hours of 2025, as UTC
cst = utc - pd.Timedelta(hours=6)
keys = [t.strftime("%Y-%m-%dT%H:00:00Z") for t, c in zip(utc, cst) if c.hour >= 20 or c.hour < 6]
held = [k for k in keys if k in dam.index and k in ci.index]
short = [k for k in held if k not in rt.index or rt[k][0] != 4]
print("window hours", len(keys), "held", len(held), "short of four intervals", len(short))
usd = mw * dam[held].sum()
usd_rt = mw * sum(rt[k][1] / 4 for k in held)
t = mw * ci[held].sum() / 1000
print("dam usd", round(usd, 2), "per mwh", round(usd / mw / len(held), 4))
print("rt usd", round(usd_rt, 2), "per mwh", round(usd_rt / mw / len(held), 4), "rt less dam", round(usd_rt - usd, 2))
print("t", round(t, 3), "kg per mwh", round(ci[held].mean(), 4))
