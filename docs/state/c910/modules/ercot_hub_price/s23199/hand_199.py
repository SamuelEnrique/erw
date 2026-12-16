"""Chain 910 (session 23199): from ercot_all_hub_prices_history alone, two ERCOT hubs' day-ahead prices (spp_dam) hour by hour over a span of
Central-time months, the mean of the first less the second over the hours both hold, each hub's mean and the hours above and below.

    <python> runs/c910/hand_199.py <ercot_all_hub_prices_history.csv> <hub a> <hub b> <first YYYY-MM> <months>
"""
import sys

import pandas as pd

path, a, b, first, k = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
parts = []
for ch in pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], chunksize=500000):
    parts.append(ch[ch["entity"].isin(["ercot:" + a, "ercot:" + b]) & (ch["variable"] == "spp_dam")])
d = pd.concat(parts).drop_duplicates(["entity", "ts_utc"])
d["t"] = pd.to_datetime(d["ts_utc"], utc=True).dt.tz_convert("America/Chicago")
start = pd.Timestamp(first + "-01", tz="America/Chicago")
end = start + pd.DateOffset(months=k)
d = d[(d["t"] >= start) & (d["t"] < end)]
w = d.pivot(index="t", columns="entity", values="value").dropna()
gap = w["ercot:" + a] - w["ercot:" + b]
print(a, "less", b, first, k, "months: hours paired", len(w), "mean gap", round(gap.mean(), 6), "means", round(w["ercot:" + a].mean(), 6),
      round(w["ercot:" + b].mean(), 6), "above", int((gap > 0).sum()), "below", int((gap < 0).sum()), "max", round(gap.max(), 4), "min", round(gap.min(), 4))
