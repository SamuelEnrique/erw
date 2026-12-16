"""Chain 910 (session 23194): from a spot price csv alone, a series' highest and lowest trading day of a year (a tie: the earliest) and its mean.

    <python> runs/c910/hand_194.py <eia_fuel_spot_prices.csv> <entity> <year>
"""
import sys

import pandas as pd

path, ent, year = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"])
d = d[(d["entity"] == ent) & (d["variable"] == "spot_price") & (d["ts_utc"].str[:4] == year)].drop_duplicates("ts_utc").sort_values("ts_utc")
hi, lo = d.loc[d["value"].idxmax()], d.loc[d["value"].idxmin()]
print(ent, year, "days", len(d), "high", hi["value"], hi["ts_utc"][:10], "low", lo["value"], lo["ts_utc"][:10], "mean", round(d["value"].mean(), 4),
      "days at the high", int((d["value"] == hi["value"]).sum()))
