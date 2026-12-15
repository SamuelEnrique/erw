"""Chain 910 (session 23060): a flat 100 MW load's day-ahead cost by month of 2025, counted with the csv module alone. CAISO: the plain
mean of SP15 and NP15 in each hour (iso_hub_prices_history, caiso_dam, lmp_dam); ERCOT: the hub average HB_HUBAVG
(ercot_all_hub_prices_history, ercot_dam). Months on the UTC clock. Only CAISO's and ERCOT's rows are kept; no other publisher's row is
read past its entity. Usage: picks_60_handcheck.py <tables folder>"""
import csv
import os
import sys

folder = sys.argv[1]


def rows(name, keep):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if keep(r):
                yield r


hours = {}
for r in rows("iso_hub_prices_history.csv", lambda r: r["entity"] in ("caiso:TH_SP15_GEN-APND", "caiso:TH_NP15_GEN-APND")):
    if r["market"] == "caiso_dam" and r["variable"] == "lmp_dam" and r["ts_utc"].startswith("2025"):
        hours.setdefault(r["ts_utc"], {})[r["entity"]] = float(r["value"])
caiso = {}
for ts, v in hours.items():
    if len(v) == 2:
        caiso.setdefault(ts[:7], []).append(sum(v.values()) / 2)
ercot = {}
for r in rows("ercot_all_hub_prices_history.csv", lambda r: r["entity"] == "ercot:HB_HUBAVG"):
    if r["market"] == "ercot_dam" and r["ts_utc"].startswith("2025"):
        ercot.setdefault(r["ts_utc"][:7], {})[r["ts_utc"]] = float(r["value"])
for grid, months in (("CAISO", {m: v for m, v in caiso.items()}), ("ERCOT", {m: list(v.values()) for m, v in ercot.items()})):
    cost = {m: sum(v) * 100 for m, v in months.items()}
    for m in sorted(cost):
        print(f"{grid} {m}: hours {len(months[m])}, USD {cost[m]:,.2f}")
    print(f"{grid}: most {max(cost, key=cost.get)} USD {max(cost.values()):,.2f}; least {min(cost, key=cost.get)} USD {min(cost.values()):,.2f}")
