"""Chain 910 (session 23169): from eia_retail_electricity_prices and eia_retail_sales_monthly alone, each state's sales-weighted average price for
one sector over a year, the states ranked (the fifty and DC), and the US.

    <python> runs/c910/hand_169.py <prices.csv> <sales.csv> <sector, e.g. IND> <year>
"""
import csv
import sys

prices, sales, sector, year = sys.argv[1:5]
val = {}
for path, what in ((prices, "p"), (sales, "s")):
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            e = r["entity"].split(":")
            if len(e) == 4 and e[3] == sector and r["ts_utc"][:4] == year and e[1] in ("retail_price", "retail_sales"):
                if (e[1] == "retail_price") == (what == "p"):
                    val.setdefault(e[2], {}).setdefault(r["ts_utc"][:7], {}).setdefault(what, float(r["value"]))
out = {}
for place, ms in val.items():
    if (len(place) == 2 and place != "PR") and len(ms) == 12 and all(len(v) == 2 for v in ms.values()):
        s = sum(v["s"] for v in ms.values())
        out[place] = sum(v["p"] * v["s"] for v in ms.values()) / s / 10
ranked = sorted((v, p) for p, v in out.items() if p != "US")
print(year, sector, "states", len(ranked), "lowest", [(p, round(v, 6)) for v, p in ranked[:5]], "highest", [(p, round(v, 6)) for v, p in ranked[-1:]],
      "US", round(out["US"], 6))
