"""Chain 910 (session 23019): three of the second thirty's new figures by another route: the csv module over the tables,
none of the answers' code and no pandas.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_second_thirty.py

d06  CAISO's curtailed solar in each month of 2025: the smallest and the largest month and the year's sum
n01  the months, of the twelve to September 2026, in which the modeled 2-hour battery at ERCOT's hub average earned
     less than USD 3,000 per MW with perfect foresight
d05  the solar requests that entered CAISO's queue in 2019, by what became of them (Berkeley Lab's file)
"""
import csv

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"


def rows(table):
    with open(f"{IN}\\{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(line for line in f if not line.startswith("#"))


by = {r["ts_utc"][:7]: float(r["value"]) for r in rows("iso_curtailment_monthly")
      if r["entity"] == "caiso:ISO" and r["variable"] == "curtailed_solar_mwh" and r["ts_utc"][:4] == "2025"}
lo, hi = min(by, key=by.get), max(by, key=by.get)
print(f"d06: {len(by)} months of 2025; smallest {lo} {by[lo]:,.0f} MWh; largest {hi} {by[hi]:,.0f} MWh; the year {sum(by.values()):,.0f} MWh")

rev = {r["ts_utc"][:7]: float(r["value"]) for r in rows("battery_stack_monthly")
       if r["entity"] == "ercot:HB_HUBAVG" and r["variable"] == "foresight_2h_revenue_total_usd_per_mw"}
twelve = [m for m in sorted(rev) if "2025-10" <= m <= "2026-09"]
under = [m for m in twelve if rev[m] < 3000]
print(f"n01: {len(twelve)} months from {twelve[0]} to {twelve[-1]}; under USD 3,000 per MW in {len(under)}: " + ", ".join(f"{m} {rev[m]:,.0f}" for m in under))

what = {}
for r in rows("lbnl_interconnection_queue"):
    year = (r.get("q_year") or "").strip()
    if r["region"] != "CAISO" or not year or int(float(year)) != 2019:
        continue
    if not any((r.get(f"type_{k}") or "").strip() == "Solar" for k in (1, 2, 3)):
        continue
    what[r["status"].strip()] = what.get(r["status"].strip(), 0) + 1
n = sum(what.values())
print(f"d05: {n} solar requests entered CAISO's queue in 2019: " + ", ".join(f"{k} {v} ({v / n * 100:.1f}%)" for k, v in sorted(what.items())))
