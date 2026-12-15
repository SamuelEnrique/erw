"""Chain 910 (session 23011): a hand check of battery_month_revenue by another route. The csv module only: no pandas and
no code shared with the module.

The module reads the table by its x_strategy, x_duration_hours and x_metric columns and takes the model's total. This
check reads the rows by the variable's own name (foresight_2h_...), takes a month as whole when the variable
foresight_2h_days_held equals the calendar's days, and builds each month's revenue as the energy row plus the ancillary
row (two other rows of the table), not the total row. It prints each headline number beside the stored card's.

    python runs/c910/handcheck_battery_month_revenue.py
"""
import calendar
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TABLE = r"C:\Users\lossa\Documents\erw\runs\c910\in\battery_stack_monthly.csv"
CARD = os.path.join(WT, "docs", "state", "c910", "modules", "battery_month_revenue", "battery_month_revenue.json")
PRE = "foresight_2h_"

energy, anc, held = {}, {}, {}
with open(TABLE, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(line for line in f if not line.startswith("#")):
        if row["entity"] != "ercot:HB_HUBAVG" or not row["variable"].startswith(PRE):
            continue
        mo, what = row["ts_utc"][:7], row["variable"][len(PRE):]
        if what == "revenue_energy_usd_per_mw":
            energy[mo] = float(row["value"])
        elif what == "revenue_ancillary_usd_per_mw":
            anc[mo] = float(row["value"])
        elif what == "days_held":
            held[mo] = int(float(row["value"]))
whole = sorted(mo for mo in held if mo in energy and mo in anc and held[mo] == calendar.monthrange(int(mo[:4]), int(mo[5:7]))[1])
last = whole[-1]
y, m = int(last[:4]), int(last[5:7])
want = []
for _ in range(12):
    want.append(f"{y:04d}-{m:02d}")
    y, m = (y, m - 1) if m > 1 else (y - 1, 12)
want.reverse()
assert all(mo in whole for mo in want), "a month of the twelve is not whole"
rev = {mo: energy[mo] + anc[mo] for mo in want}
hi = max(want, key=lambda mo: rev[mo])
lo = min(want, key=lambda mo: rev[mo])
mine = {"months": len(want), "first_month": want[0], "last_month": want[-1], "high_month": hi, "high_usd_per_mw": rev[hi], "low_month": lo,
        "low_usd_per_mw": rev[lo], "gap_usd_per_mw": rev[hi] - rev[lo], "low_below_high_pct": (rev[hi] - rev[lo]) / rev[hi] * 100,
        "sum_usd_per_mw": sum(rev.values())}
for mo in want:
    mine["usd_per_mw_" + mo] = rev[mo]
with open(CARD, encoding="utf-8") as f:
    card = json.load(f)
n, bad = card["numbers"], 0
print("question:", card["question"])
print("the card:", card["subtitle"])
print("months held but not whole after", last + ":", {mo: f"{held[mo]} days held" for mo in sorted(held) if mo > last})
for k, v in mine.items():
    c = n.get(k)
    if isinstance(v, str) or isinstance(v, int):
        ok = str(c) == str(v)
        print(f"{k:24s} hand {v!s:>14s}   card {c!s:>14s}   {'match' if ok else 'DIFFERENT'}")
    else:
        places = 1 if k.endswith("_pct") else 0      # the card prints USD to the dollar and the percent to one place
        ok = round(c, places) == round(v, places) and abs(c - v) < 0.01      # the energy and ancillary rows are each rounded to 4 places
        print(f"{k:24s} hand {v:14.4f}   card {c:14.4f}   {'match' if ok else 'DIFFERENT'}")
    bad += 0 if ok else 1
print(f"{len(mine)} figures checked, {bad} different")
sys.exit(1 if bad else 0)
