"""Chain 910 (session 23154): from eia_retail_sales_monthly alone, a place and sector's retail sales summed over each calendar year named, with
the count of months, and the later less the earlier.

    <python> runs/c910/hand_154.py <eia_retail_sales_monthly.csv> <US:IND> <year> <year>
"""
import csv
import sys

path, key, years = sys.argv[1], sys.argv[2], sys.argv[3:]
s = {y: {} for y in years}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == f"eia:retail_sales:{key}" and r["ts_utc"][:4] in s:
            s[r["ts_utc"][:4]][r["ts_utc"][:7]] = float(r["value"])
for y in years:
    print(key, y, "months", len(s[y]), "sales", round(sum(s[y].values()), 2), "unit as the table gives it")
print("later less earlier", round(sum(s[max(years)].values()) - sum(s[min(years)].values()), 2))
