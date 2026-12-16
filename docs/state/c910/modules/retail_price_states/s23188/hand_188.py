"""Chain 910 (session 23188): from the two EIA csv files alone, each state's average retail price over a year for one sector (its twelve
monthly prices weighted by each month's sales), the fifty states and DC ranked, in cents per kWh.

    <python> runs/c910/hand_188.py <eia_retail_electricity_prices.csv> <eia_retail_sales_monthly.csv> <sector code> <year> <how many>
"""
import sys

import pandas as pd

prices, sales, sector, year, k = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])


def read(path, prefix):
    skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
    d = pd.read_csv(path, skiprows=skip, usecols=["entity", "ts_utc", "value"], dtype=str)
    d = d[d["entity"].str.startswith(prefix) & d["entity"].str.endswith(":" + sector) & (d["ts_utc"].str[:4] == year)].drop_duplicates(["entity", "ts_utc"]).copy()
    d["place"] = d["entity"].str.split(":").str[2]
    d["v"] = d["value"].astype(float)
    return d.set_index(["place", "ts_utc"])["v"]


p = read(prices, "eia:retail_price:")
s = read(sales, "eia:retail_sales:")
j = pd.concat([p.rename("p"), s.rename("s")], axis=1).dropna()
by = j.groupby(level="place").apply(lambda x: (x["p"] * x["s"]).sum() / x["s"].sum() / 10)
months = j.groupby(level="place").size()
by = by[(months == 12) & (by.index != "US") & (by.index != "PR") & (by.index.str.len() == 2)]
print("states", len(by))
r = by.sort_values(ascending=False)
print("highest", [(st, round(v, 4)) for st, v in r.head(k).items()])
print("lowest", [(st, round(v, 4)) for st, v in r.tail(1).items()])
