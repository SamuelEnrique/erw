"""Chain 910 (session 23011): a hand check of battery_fleet_years by another route. The csv module only: no pandas and
no code shared with the module.

The module reads the row of the United States (us:total). This check does not use that row: it adds up, for each
December and for the latest month, battery_operating_mw over the table's eight parts (the seven grids' balancing areas
and us:outside_isos), which the method note says make the United States, in whole ten-thousandths of a MW. Only the
sums are printed; no part's own figure is. It also adds the five duration buckets of us:total
(battery_operating_mw_<bucket>), which the note says sum to the same MW.

    python runs/c910/handcheck_battery_fleet_years.py
"""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TABLE = r"C:\Users\lossa\Documents\erw\runs\c910\in\storage_buildout_monthly.csv"
CARD = os.path.join(WT, "docs", "state", "c910", "modules", "battery_fleet_years", "battery_fleet_years.json")
BUCKETS = ("lt2h", "2to4h", "4to6h", "ge6h", "energy_not_reported")

parts, n_parts, buckets, months = {}, {}, {}, set()
with open(TABLE, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(line for line in f if not line.startswith("#")):
        mo = row["ts_utc"][:7]
        tenk = round(float(row["value"]) * 10000)
        if row["variable"] == "battery_operating_mw" and row["entity"] != "us:total":
            parts[mo] = parts.get(mo, 0) + tenk
            n_parts.setdefault(mo, set()).add(row["entity"])
            months.add(mo)
        elif row["entity"] == "us:total" and row["variable"] in ["battery_operating_mw_" + b for b in BUCKETS]:
            buckets[mo] = buckets.get(mo, 0) + tenk
latest = max(months)
decembers = sorted(mo for mo in months if mo.endswith("-12"))[-5:]
with open(CARD, encoding="utf-8") as f:
    card = json.load(f)
n, bad, checked = card["numbers"], 0, 0
print("question:", card["question"])
print("the card:", card["subtitle"])
mine = {"year_ends": len(decembers), "first_year": int(decembers[0][:4]), "last_year": int(decembers[-1][:4]), "latest_month": latest}
for mo in decembers:
    mine["mw_" + mo[:4]] = parts[mo] / 10000
mine["first_mw"], mine["last_mw"] = parts[decembers[0]] / 10000, parts[decembers[-1]] / 10000
mine["change_mw"] = (parts[decembers[-1]] - parts[decembers[0]]) / 10000
mine["times"] = parts[decembers[-1]] / parts[decembers[0]]
mine["latest_mw"] = parts[latest] / 10000
for k, v in mine.items():
    c = n.get(k)
    if isinstance(v, (int, str)):
        ok = str(c) == str(v)
        print(f"{k:14s} sum of the parts {v!s:>12s}   card {c!s:>12s}   {'match' if ok else 'DIFFERENT'}")
    else:
        places = 1 if k == "times" else 0      # the card prints MW whole and the multiple to one place
        ok = round(c, places) == round(v, places) and abs(c - v) < 0.05
        print(f"{k:14s} sum of the parts {v:12.4f}   card {c:12.4f}   {'match' if ok else 'DIFFERENT'}")
    checked += 1
    bad += 0 if ok else 1
for mo in decembers + [latest]:
    key = "latest_mw" if mo == latest else "mw_" + mo[:4]
    ok = len(n_parts[mo]) == 8 and abs(buckets[mo] / 10000 - n[key]) < 0.05
    print(f"{mo}: {len(n_parts[mo])} parts added; the five duration buckets of the United States sum to {buckets[mo] / 10000:.4f} MW   card {n[key]:.4f}   "
          f"{'match' if ok else 'DIFFERENT'}")
    checked += 1
    bad += 0 if ok else 1
print(f"{checked} figures checked, {bad} different")
sys.exit(1 if bad else 0)
