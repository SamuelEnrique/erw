"""Chain 910 (session 23202): from eia_retail_electricity_prices and eia_retail_sales_monthly alone, the states not whole in a year for a sector
(the months missing, price or sales), and every state's sales-weighted price over the months it holds, ranked.

    <python> runs/c910/hand_202.py <in folder> <sector> <year>
"""
import os
import sys

import pandas as pd

folder, sector, year = sys.argv[1], sys.argv[2], sys.argv[3]


def read(name, kind):
    p = os.path.join(folder, name + ".csv")
    skip = sum(1 for line in open(p, encoding="utf-8") if line.startswith("#"))
    d = pd.read_csv(p, skiprows=skip, usecols=["entity", "ts_utc", "value"], dtype=str)
    d = d[d["entity"].str.startswith(f"eia:{kind}:") & d["entity"].str.endswith(":" + sector) & (d["ts_utc"].str[:4] == year)].copy()
    d["place"] = d["entity"].str.split(":").str[2]
    d["month"] = d["ts_utc"].str[:7]
    d["value"] = d["value"].astype(float)
    return d.drop_duplicates(["place", "month"]).set_index(["place", "month"])["value"]


price = read("eia_retail_electricity_prices", "retail_price")
sales = read("eia_retail_sales_monthly", "retail_sales")
places = sorted(set(price.index.get_level_values(0)) | set(sales.index.get_level_values(0)))
months = [f"{year}-{k:02d}" for k in range(1, 13)]
ranked = []
for p in places:
    gone_p = [m for m in months if (p, m) not in price.index]
    gone_s = [m for m in months if (p, m) not in sales.index]
    both = [m for m in months if (p, m) in price.index and (p, m) in sales.index]
    if gone_p or gone_s:
        print(p, "missing price", gone_p, "missing sales", gone_s, "monthly price cents min", round(min(price[(p, m)] for m in months if (p, m) in price.index) / 10, 4),
              "max", round(max(price[(p, m)] for m in months if (p, m) in price.index) / 10, 4))
    if both:
        v = sum(price[(p, m)] * sales[(p, m)] for m in both) / sum(sales[(p, m)] for m in both) / 10
        ranked.append((round(v, 4), p, len(both)))
for v, p, k in sorted(ranked)[:6]:
    print("low", p, v, k, "months")
for v, p, k in sorted(ranked)[-4:]:
    print("high", p, v, k, "months")
