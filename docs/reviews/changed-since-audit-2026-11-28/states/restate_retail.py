"""/states, the retail part changed since its audit (f86b669e0: the twelve months end at the newest month with sales).
An independent restatement with the standard library, from the method note's arithmetic (revenue is sales times price
for the same month and sector, rounded to the dollar; the twelve months' price is their revenue over their sales), of
the twelve-month figures of three places (Texas, Vermont, the United States) and of the index's all-sector price, set
against the page files on disk. Reads, read only, the main copy's eia_retail_sales_monthly and
eia_retail_electricity_prices (retrieved 5 November 2026, to 2026-08). Run from the repository root:
    python restate_retail.py C:/Users/lossa/Documents/erw/warehouse/output"""
import csv
import json
import sys
from decimal import Decimal, ROUND_HALF_EVEN

IN = sys.argv[1]
PLACES = ["TX", "VT", "US"]
SECT = {"RES": "residential", "COM": "commercial", "IND": "industrial", "TRA": "transportation", "ALL": "all"}


def rows(name):
    with open(f"{IN}/{name}.csv", encoding="utf-8") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


sales, price = {}, {}
for r in rows("eia_retail_sales_monthly"):
    if r["variable"] != "retail_sales":
        continue
    _, _, st, sec = r["entity"].split(":")
    if st in PLACES and sec in SECT and r["value"] != "":
        sales[(st, sec, r["ts_utc"][:7])] = float(r["value"])
for r in rows("eia_retail_electricity_prices"):
    _, _, st, sec = r["entity"].split(":")
    if st in PLACES and sec in SECT and r["value"] != "":
        price[(st, sec, r["ts_utc"][:7])] = float(r["value"])


def months_back(end, n):
    y, m = int(end[:4]), int(end[5:])
    out = []
    for _ in range(n):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    return out[::-1]


def r0(x):
    return float(Decimal(repr(x)).quantize(Decimal("1"), rounding=ROUND_HALF_EVEN))


out = {"tables": {"sales_newest": max(k[2] for k in sales), "price_newest": max(k[2] for k in price)}, "places": {}}
gaps = 0
checked = 0
for st in PLACES:
    f = json.load(open(f"site/data/states/{st.lower()}.json", encoding="utf-8"))
    r = f["retail"]
    end = max(k[2] for k in sales if k[0] == st)
    win = months_back(end, 12)
    res = {"window_restated": [win[0], win[-1]], "window_file": [r["last12"]["from"], r["last12"]["to"]],
           "file_newest_month_drawn": r["months"][-1], "file_vintage": r.get("vintage"), "sectors": {}}
    for sec, name in SECT.items():
        a = [sales.get((st, sec, mo)) for mo in win]
        p = [price.get((st, sec, mo)) for mo in win]
        if any(x is None for x in a) or any(x is None for x in p):
            mine = None
        else:
            rev = sum(r0(round(x, 1) * round(y, 2)) for x, y in zip(a, p))
            s = sum(round(x, 1) for x in a)
            mine = {"sales_mwh": round(s, 1), "revenue_usd": rev, "price_usd_per_mwh": round(rev / s, 2) if s else None}
        theirs = r["last12"]["by_sector"][name]
        same = mine is not None and all(abs((mine[k] or 0) - (theirs[k] or 0)) <= (0.11 if k == "sales_mwh" else 1.0 if k == "revenue_usd" else 0.005)
                                        for k in mine)
        checked += 1
        gaps += 0 if same else 1
        res["sectors"][name] = {"restated": mine, "file": theirs, "equal": same}
    out["places"][st] = res
ix = json.load(open("site/data/states/index.json", encoding="utf-8"))
ixrows = {r["state"]: r for r in ix["states"]}
out["index_all_52_equal_to_files"] = sum(1 for r in ix["states"] if r["price_all_last12_usd_per_mwh"] == json.load(open("site/data/states/" + r["file"], encoding="utf-8"))["retail"]["last12"]["by_sector"]["all"]["price_usd_per_mwh"])
out["index_rows"] = len(ix["states"])
out["index_price_null"] = sum(1 for r in ix["states"] if r["price_all_last12_usd_per_mwh"] is None)
for st in PLACES:
    f = json.load(open(f"site/data/states/{st.lower()}.json", encoding="utf-8"))
    row = ixrows.get(st) or ixrows.get(st.lower())
    out["places"][st]["index_price_all"] = row.get("price_all_last12_usd_per_mwh") if row else "no row"
    out["places"][st]["file_price_all"] = f["retail"]["last12"]["by_sector"]["all"]["price_usd_per_mwh"]
out["checked_sectors"], out["gaps"] = checked, gaps
json.dump(out, sys.stdout, indent=1)
