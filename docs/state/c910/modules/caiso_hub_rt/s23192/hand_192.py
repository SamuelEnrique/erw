"""Chain 910 (session 23192): from iso_hub_prices_history alone, a CAISO hub's mean real-time price (lmp_rtm_15m_mean) in each month of a year,
the months on California standard time (UTC-8).

    <python> runs/c910/hand_192.py <iso_hub_prices_history.csv> <node> <year>
"""
import sys

import pandas as pd

path, node, year = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
d = d[(d["entity"] == "caiso:" + node) & (d["variable"] == "lmp_rtm_15m_mean")].drop_duplicates("ts_utc").copy()
t = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_localize(None) - pd.Timedelta(hours=8)
d["month"], d["v"] = t.dt.strftime("%Y-%m"), d["value"].astype(float)
d = d[d["month"].str[:4] == year]
m = d.groupby("month")["v"].agg(["mean", "size"])
for k, r in m.iterrows():
    print(k, round(r["mean"], 4), int(r["size"]))
print("lowest", m["mean"].idxmin(), round(m["mean"].min(), 4), "highest", m["mean"].idxmax(), round(m["mean"].max(), 4), "year", round(d["v"].mean(), 4))
