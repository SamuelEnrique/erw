"""Chain 910 (session 23023): two of the third thirty's figures by another route: the csv module over the tables, none
of the answers' code and no pandas.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_third_thirty.py

y01  the modeled 4-hour battery at ERCOT's hub average, perfect foresight: the sum of the twelve months to September 2026
y03  ECRS in ERCOT's day-ahead market in 2024: the mean of the daily means, and the days of 2023 the table holds
"""
import csv

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"


def rows(table):
    with open(f"{IN}\\{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(line for line in f if not line.startswith("#"))


rev = {r["ts_utc"][:7]: float(r["value"]) for r in rows("battery_stack_monthly")
       if r["entity"] == "ercot:HB_HUBAVG" and r["variable"] == "foresight_4h_revenue_total_usd_per_mw"}
twelve = [m for m in sorted(rev) if "2025-10" <= m <= "2026-09"]
print(f"y01: {len(twelve)} months from {twelve[0]} to {twelve[-1]}: sum USD {sum(rev[m] for m in twelve):,.0f} per MW; "
      f"lowest {min(twelve, key=rev.get)} {min(rev[m] for m in twelve):,.0f}; highest {max(twelve, key=rev.get)} {max(rev[m] for m in twelve):,.0f}")

days = {}
for r in rows("ercot_as_prices_daily"):
    if r["entity"] == "ercot:ECRS" and r["variable"] == "mcpc_dam_mean":
        days[r["ts_utc"][:10]] = float(r["value"])
y24 = [v for d, v in days.items() if d[:4] == "2024"]
y23 = sorted(d for d in days if d[:4] == "2023")
print(f"y03: ECRS 2024: {len(y24)} days, mean of the daily means USD {sum(y24) / len(y24):.4f} per MW per hour; 2023: {len(y23)} days held, "
      f"from {y23[0]} to {y23[-1]}")
