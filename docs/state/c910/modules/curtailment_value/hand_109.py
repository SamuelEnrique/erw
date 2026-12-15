"""Chain 910 (session 23109): CAISO's curtailed wind and solar of a year valued at the hour's day-ahead price (the plain mean of SP15 and NP15
from iso_hub_prices_history), with the csv module alone. Curtailment: every curtailed_solar_* and curtailed_wind_* row of freq PT5M (MW x
5/60) or PT1H (MWh) above zero, summed by UTC hour, the year on Pacific standard time (UTC-8).

    <python> runs/c910/hand_109.py <caiso_curtailment_intervals.csv> <iso_hub_prices_history.csv> <year>
"""
import csv
import sys

cpath, ppath, year = sys.argv[1], sys.argv[2], int(sys.argv[3])
lo, hi = f"{year}-01-01T08", f"{year + 1}-01-01T08"
mwh = {}
with open(cpath, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:ISO" or r["freq"] not in ("PT5M", "PT1H"):
            continue
        if not (r["variable"].startswith("curtailed_solar_") or r["variable"].startswith("curtailed_wind_")):
            continue
        h = r["ts_utc"][:13]
        if not (lo <= h < hi):
            continue
        v = float(r["value"]) * (5 / 60 if r["freq"] == "PT5M" else 1)
        if v > 0:
            mwh[h] = mwh.get(h, 0.0) + v
price = {"TH_SP15_GEN-APND": {}, "TH_NP15_GEN-APND": {}}
with open(ppath, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["market"] == "caiso_dam" and r["node"] in price and lo <= r["ts_utc"][:13] < hi:
            price[r["node"]].setdefault(r["ts_utc"][:13], float(r["value"]))
val, got, lack, neg = 0.0, 0.0, 0, 0.0
for h, m in mwh.items():
    a, b = price["TH_SP15_GEN-APND"].get(h), price["TH_NP15_GEN-APND"].get(h)
    if a is None or b is None:
        lack += 1
        continue
    p = (a + b) / 2
    val += m * p
    got += m
    if p < 0:
        neg += m
print("hours", len(mwh), "lacking_history_price", lack, "mwh_priced", round(got, 3), "value_usd", round(val, 2), "per_mwh", round(val / got, 4),
      "mwh_below_zero", round(neg, 3))
