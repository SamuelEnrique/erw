"""Chain 910 (session 23198): from ercot_peak_premium_annual alone, the evening premium (peak_minus_midday_median) of each whole year at a hub
(every 15-minute interval held), with the widest and narrowest.

    <python> runs/c910/hand_198.py <ercot_peak_premium_annual.csv> <hub>
"""
import sys

import pandas as pd

path, hub = sys.argv[1], sys.argv[2]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"])
d = d[d["entity"] == "ercot:" + hub]
d = d[d["ts_utc"].str[5:7] == "01"].assign(y=lambda x: x["ts_utc"].str[:4])
p = d[d["variable"] == "peak_minus_midday_median"].set_index("y")["value"]
n = d[d["variable"] == "n_intervals"].set_index("y")["value"]
whole = [y for y in p.index if n.get(y, 0) >= (366 if int(y) % 4 == 0 else 365) * 96]
w = p[whole].sort_index()
for y, v in w.items():
    print(hub, y, v, int(n[y]))
print("widest", w.idxmax(), w.max(), "narrowest", w.idxmin(), w.min(), "years", len(w))
