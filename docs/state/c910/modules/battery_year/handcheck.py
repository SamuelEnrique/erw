"""Chain 910 (session 23063): a modeled battery's revenue per MW over a calendar year, counted with the csv module alone from
battery_stack_monthly: the sum of the year's twelve local months of <strategy>_<N>h_revenue_total_usd_per_mw (and the energy and ancillary
parts), each month whole (days_held equal to the month's days). ERCOT's hub average only. Usage: batt_63_handcheck.py <tables folder>"""
import calendar
import csv
import os
import sys

folder = sys.argv[1]
want = {("foresight", 4, 2025), ("foresight", 2, 2023), ("foresight", 2, 2024), ("foresight", 2, 2025), ("dayahead", 2, 2025)}
vals = {}
with open(os.path.join(folder, "battery_stack_monthly.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "ercot:HB_HUBAVG":
            continue
        key = (r["x_strategy"], int(float(r["x_duration_hours"])), int(r["ts_utc"][:4]))
        if key in want:
            vals.setdefault(key, {}).setdefault(r["ts_utc"][:7], {})[r["x_metric"]] = float(r["value"])
for key in sorted(want):
    months = vals.get(key, {})
    whole = [m for m, v in months.items() if v.get("days_held") == calendar.monthrange(int(m[:4]), int(m[5:7]))[1]]
    tot = sum(v["revenue_total_usd_per_mw"] for v in months.values())
    en = sum(v["revenue_energy_usd_per_mw"] for v in months.values())
    an = sum(v["revenue_ancillary_usd_per_mw"] for v in months.values())
    print(f"{key[0]} {key[1]}h {key[2]}: months {len(months)}, whole {len(whole)}; total {tot:,.4f}; energy {en:,.4f}; ancillary {an:,.4f}; "
          f"energy plus ancillary less total {en + an - tot:.6f}")
