#!/usr/bin/env python3
"""The second route for the findings whose tables hold commas inside names, or need two tables: the standard library's csv reader, no pandas, nothing from figures.py.
Usage: check_rows.py <folder of the csv files>"""
import csv, os, statistics as st, sys
from collections import defaultdict as dd
def rows(t):
    with open(os.path.join(sys.argv[1], t + ".csv"), encoding="utf-8", newline="") as f: yield from csv.DictReader(l for l in f if not l.startswith("#"))
gas, new, sea = dd(float), dd(float), 0
for t in ("eia860m_operating_generators", "eia860m_retired_generators_all"):
    for r in rows(t):
        mw = float(r["capacity_mw"] or 0); y = r["operating_year"][:4]
        if r["technology_group"] == "natural_gas": gas[y] += mw / 1e3
        if t.endswith("operating_generators"):
            if y == "2026": new[r["technology_group"]] += mw / 1e3
            if r["prime_mover"] == "WS": sea += mw / 1e3
print(f"gas2002: 2002 {gas['2002']:.1f}, 2019 to 2025 {sum(gas[str(y)] for y in range(2019, 2026)):.1f}, with 2026 {sum(gas[str(y)] for y in range(2019, 2027)):.1f}")
a = sum(new.values()); print(f"newpower: solar, batteries, wind {(new['solar'] + new['storage'] + new['wind']) / a * 100:.1f}%, gas {new['natural_gas'] / a * 100:.1f}% of {a:.1f} GW\noffshore: America {sea:.2f} GW")
cpi, vin = {}, ""
for r in rows("eia_steo_forecasts"):
    if r["entity"] == "eia_steo:CICPIUS":
        if r["vintage"] > vin: vin, cpi = r["vintage"], {}
        if r["vintage"] == vin: cpi[r["ts_utc"][:7]] = float(r["value"] or "nan")
kwh, cus, usd = {}, {}, {}
for r in rows("eia_retail_sales_monthly"):
    if r["entity"].endswith(":RES"): (kwh if r["variable"] == "retail_sales" else cus)[r["entity"].split(":")[2], r["ts_utc"][:7]] = float(r["value"] or 0)
for r in rows("eia_retail_electricity_prices"):
    if r["entity"].endswith(":RES"): usd[r["entity"].split(":")[2], r["ts_utc"][:7]] = float(r["value"] or 0)
b = {y: st.mean(usd["US", f"{y}-{m:02d}"] * kwh["US", f"{y}-{m:02d}"] / cus["US", f"{y}-{m:02d}"] / cpi[f"{y}-{m:02d}"] for m in range(1, 10)) for y in (2010, 2015, 2021, 2026)}
print("bill after inflation, 2026 against " + ", ".join(f"{y}: {(b[2026] / b[y] - 1) * 100:+.1f}%" for y in (2010, 2015, 2021)))
d = sum(kwh["US", f"2025-{m:02d}"] for m in range(1, 13)) * 1000 / st.mean(cus["US", f"2025-{m:02d}"] for m in range(1, 13)) / 365; print(f"prompt: {d:.1f} kWh a day, {d * 1000 / .24:,.0f} prompts")
gen = dd(float)
for r in rows("eia_state_generation_monthly"):
    if r["ts_utc"].startswith("2025"): p = r["entity"].split(":"); gen[p[2], p[3]] += float(r["value"] or 0)
S = sorted({s for s, _ in kwh if len(s) == 2 and s not in ("US", "DC", "PR")} & {s for s, _ in gen}); assert len(S) == 50, len(S)
def price(s, y): k = [f"{y}-{m:02d}" for m in range(1, 13)]; return sum(usd[s, i] * kwh[s, i] for i in k) / sum(kwh[s, i] for i in k)
up = {s: (price(s, 2025) / price(s, 2015) - 1) * 100 for s in S}; top = sorted(S, key=lambda s: -(gen[s, "WND"] + gen[s, "SUN"]) / gen[s, "ALL"])[:10]
print(f"windy: {' '.join(top)}: typical rise {st.median(up[s] for s in top):.1f}%, the other forty {st.median(up[s] for s in S if s not in top):.1f}%, California {up['CA']:.1f}%")
