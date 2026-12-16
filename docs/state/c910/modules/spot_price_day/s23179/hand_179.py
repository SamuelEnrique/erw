"""Chain 910 (session 23179): from the spot price table alone, the largest change from one trading day to the next within a span of days.

    <python> runs/c910/hand_179.py <eia_fuel_spot_prices.csv> <entity> <first day> <last day>
"""
import sys

import pandas as pd

path, ent, a, b = sys.argv[1:5]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
d = d[(d["entity"] == ent) & (d["variable"] == "spot_price")].copy()
d["day"] = d["ts_utc"].str[:10]
d = d[(d["day"] >= a) & (d["day"] <= b)].sort_values("day").reset_index(drop=True)
d["v"] = d["value"].astype(float)
d["step"] = d["v"].diff()
print("days", len(d), "moves", d["step"].notna().sum())
for label, i in (("largest either way", d["step"].abs().idxmax()), ("largest rise", d["step"].idxmax()), ("largest fall", d["step"].idxmin())):
    print(label, d.loc[i, "day"], "from", d.loc[i - 1, "day"], round(d.loc[i - 1, "v"], 4), "to", round(d.loc[i, "v"], 4),
          "step", round(d.loc[i, "step"], 4), "pct", round(d.loc[i, "step"] / d.loc[i - 1, "v"] * 100, 4))
