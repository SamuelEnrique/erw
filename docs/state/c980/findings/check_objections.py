#!/usr/bin/env python3
"""A second route for objections.json: csv and statistics only, no pandas, nothing read from figures.json.   python check_objections.py <csv folder>   exit 1 on a difference"""
import csv, json, os, statistics as st, sys
F = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(os.path.join(H, "objections.json"), encoding="utf-8")); bad = 0
def rows(t):
    with open(f"{F}/{t}.csv", encoding="utf-8", newline="") as h:
        yield from csv.DictReader(l for l in h if not l.startswith("#"))
def say(n, a, b, tol):
    global bad; ok = abs(a - b) <= tol; bad += not ok; print("ok  " if ok else "DIFFERS", n, round(a, 3), b)
cpi = {}
for r in rows("eia_steo_forecasts"):
    if r["entity"] == "eia_steo:CICPIUS": cpi.setdefault(r["vintage"], {})[r["ts_utc"][:7]] = float(r["value"])
cpi = cpi[max(cpi)]; sales, cust, rise = {}, {}, {}
for r in rows("eia_retail_sales_monthly"):
    if r["entity"].endswith(":US:RES"): (sales if r["variable"] == "retail_sales" else cust if r["variable"] == "customers" else {})[r["ts_utc"][:7]] = float(r["value"])
    p = r["entity"].split(":")
    if p[-1] == "RES" and r["variable"] == "retail_sales" and r["ts_utc"][:4] in ("2015", "2025"): rise.setdefault(p[-2], {})[r["ts_utc"][:7]] = [float(r["value"]), None]
price = {}
for r in rows("eia_retail_electricity_prices"):
    p = r["entity"].split(":")
    if p[-1] == "RES":
        if p[-2] == "US": price[r["ts_utc"][:7]] = float(r["value"])
        if r["ts_utc"][:7] in rise.get(p[-2], {}): rise[p[-2]][r["ts_utc"][:7]][1] = float(r["value"])
base = st.mean(cpi[f"2026-{m:02d}"] for m in range(1, 10))
for y in ("2010", "2021", "2026"):
    M = [f"{y}-{m:02d}" for m in range(1, 10)]; s = sum(sales[m] for m in M)
    say(f"kWh a month {y}", s / sum(cust[m] for m in M) * 1000, O["bill"]["kwh_a_month"][y], 1)
    say(f"cents of 2026 per kWh {y}", sum(sales[m] * price[m] / 10 * base / cpi[m] for m in M) / s, O["bill"]["cents_per_kwh_2026_dollars"][y], .02)
gen = {}
for r in rows("eia_state_generation_monthly"):
    p = r["entity"].split(":")
    if r["ts_utc"][:4] == "2025" and p[3] in ("WND", "SUN", "ALL"): gen.setdefault(p[2], {}).setdefault(p[3], 0); gen[p[2]][p[3]] += float(r["value"])
up = {}
for s, m in rise.items():
    y = {k: [v for q, v in m.items() if q[:4] == k] for k in ("2015", "2025")}
    if s in gen and len(s) == 2 and s not in ("US", "DC") and all(len(v) == 12 and all(x[1] is not None for x in v) for v in y.values()):
        a, b = (sum(x[0] * x[1] for x in y[k]) / sum(x[0] for x in y[k]) for k in ("2015", "2025")); up[s] = (b / a - 1) * 100
share = {s: (gen[s].get("WND", 0) + gen[s].get("SUN", 0)) / gen[s]["ALL"] for s in up}; top = sorted(share, key=share.get)[-10:]
W = "MN IA MO ND SD NE KS OK TX AR LA MT WY CO NM ID UT AZ NV WA OR CA".split(); print(len(up), "states; the ten:", *sorted(top)); w = O["windy"]
say("the ten, median rise", st.median(up[s] for s in top), w["medians_by_cut"]["10"][0], .1); say("the other states", st.median(up[s] for s in up if s not in top), w["medians_by_cut"]["10"][1], .1)
say("the other western states", st.median(up[s] for s in W if s not in top), w["west_of_the_mississippi"]["the_other_twelve_median"], .1)
jan_aug = lambda y: st.mean(cpi[f"{y}-{m:02d}"] for m in range(1, 9)); say("prices, 2026 over 2019", jan_aug(2026) / jan_aug(2019), O["chips"]["prices_2026_over_2019"], .002)
print("chips, 2026 over 2019 after inflation:", round(O["chips"]["figures"]["jan_aug"]["2026"] / O["chips"]["figures"]["jan_aug"]["2019"] / O["chips"]["prices_2026_over_2019"], 2)); sys.exit(bool(bad))
