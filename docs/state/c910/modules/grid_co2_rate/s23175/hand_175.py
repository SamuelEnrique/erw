"""Chain 910 (session 23175): from the csv files alone, ERCOT's average CO2 rate (EIA-930, ERCO, intensity_demand) in each UTC month of a year,
the months holding 99 percent of their hours ranked, and one ERCOT hub's mean day-ahead price over the top month's UTC hours (the history,
then the daily table for an hour it lacks).

    <python> runs/c910/hand_175.py <tables folder> <year> <hub node, as HB_NORTH>
"""
import os
import sys

import pandas as pd

folder, year, node = sys.argv[1], sys.argv[2], sys.argv[3]


def read(name):
    return pd.read_csv(os.path.join(folder, name + ".csv"), comment="#", dtype=str)


ci = read("carbon_intensity_hourly")
ci = ci[(ci["entity"] == "eia930:ERCO") & (ci["variable"] == "intensity_demand") & ci["value"].notna() & (ci["value"] != "")]
ci = ci.drop_duplicates("ts_utc", keep="last")
ci = ci[ci["ts_utc"].str[:4] == year]
ci["month"] = ci["ts_utc"].str[:7]
g = ci.assign(v=ci["value"].astype(float)).groupby("month")["v"].agg(["count", "mean"])
g["in_month"] = [pd.Period(m, "M").days_in_month * 24 for m in g.index]
ranked = g[g["count"] >= 0.99 * g["in_month"]]
print(g.round(4).to_string())
top = ranked["mean"].idxmax()
print("ranked", len(ranked), "top", top, round(ranked["mean"].max(), 4), "low", ranked["mean"].idxmin(), round(ranked["mean"].min(), 4),
      "year mean", round(ci["value"].astype(float).mean(), 4))
hist = read("ercot_all_hub_prices_history")
d = hist[(hist["market"] == "ercot_dam") & (hist["node"] == node) & hist["ts_utc"].str.endswith(":00:00Z")].drop_duplicates("ts_utc")
daily = read("iso_dam_hub_prices")
daily = daily[(daily["market"] == "ercot_dam") & (daily["node"] == node) & daily["ts_utc"].str.endswith(":00:00Z")].drop_duplicates("ts_utc")
d = pd.concat([d, daily[~daily["ts_utc"].isin(d["ts_utc"])]])
m = d[d["ts_utc"].str[:7] == top]
print(node, top, "hours", len(m), "mean", round(m["value"].astype(float).mean(), 4))
