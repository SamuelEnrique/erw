"""Chain 910 (session 23182): from EIA's retail price and sales tables alone, a state's sector price over each of two whole years, weighted by
each month's sales, and the change in percent.

    <python> runs/c910/hand_182.py <eia_retail_electricity_prices.csv> <eia_retail_sales_monthly.csv> <sector> <year 1> <year 2> <state> [...]
"""
import sys

import pandas as pd


def read(path):
    skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
    return pd.read_csv(path, skiprows=skip, usecols=["entity", "ts_utc", "value"], dtype=str)


prices, sales, sector, y1, y2 = read(sys.argv[1]), read(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
for st in sys.argv[6:]:
    a = prices[prices["entity"] == f"eia:retail_price:{st}:{sector}"]
    p = pd.Series(a["value"].astype(float).values, index=a["ts_utc"].str[:7].values)
    b = sales[sales["entity"] == f"eia:retail_sales:{st}:{sector}"]
    s = pd.Series(b["value"].astype(float).values, index=b["ts_utc"].str[:7].values)
    got = {}
    for y in (y1, y2):
        ms = [m for m in p.index if m[:4] == y and m in s.index]
        got[y] = (len(ms), (p[ms] * s[ms]).sum() / s[ms].sum() / 10)
    print(st, {y: (k, round(v, 6)) for y, (k, v) in got.items()}, "change pct", round((got[y2][1] - got[y1][1]) / got[y1][1] * 100, 4))
