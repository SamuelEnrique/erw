#!/usr/bin/env python3
"""Each region's hourly December temperature from its NOAA stations (noaa_region_station_hourly_<year>, noaa_region_stations' weights).
A station's departure from its own December mean for that hour is averaged over the stations that reported (at least 60% of the
region's weight) and added to the region's own mean, so a silent station does not shift the region.
region_weather_hourly is not used: it leaves an hour out when any one station is silent. Usage: temps.py <folder>"""
import sys, pandas as pd
O = sys.argv[1]; n = sum(1 for l in open(O + "/stationlist.csv", encoding="utf-8") if l[0] == "#")
w = pd.read_csv(O + "/stationlist.csv", skiprows=n); w = w[w.variable == "station_weight"][["node", "x_region", "value"]].rename(columns={"value": "w"})
t = pd.read_csv(O + "/stations.csv", names=["node", "ts", "f"]).merge(w, on="node"); t["h"] = t.ts.str[11:13]
t["m"] = t.groupby(["node", "x_region", "h"]).f.transform("mean"); t["wa"] = t.w * (t.f - t.m)
g = t.groupby(["x_region", "ts"]).agg(wa=("wa", "sum"), w=("w", "sum"), h=("h", "first")).reset_index()
k = t.drop_duplicates(["node", "x_region", "h"]); k = k.assign(wm=k.w * k.m).groupby(["x_region", "h"])[["wm", "w"]].sum(); base = (k.wm / k.w).rename("b").reset_index(); W = w.groupby("x_region").w.sum()
g = g[g.w >= .6 * g.x_region.map(W)].merge(base, on=["x_region", "h"]); g["f"] = g.b + g.wa / g.w
g["e"] = "eia930:" + g.x_region; g[["e", "ts", "f"]].round(2).to_csv(O + "/temp.csv", header=False, index=False); print(len(g), "region-hours")
