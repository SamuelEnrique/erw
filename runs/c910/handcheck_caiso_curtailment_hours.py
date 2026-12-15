"""Chain 910, builder 3: the hand check of caiso_curtailment_hours by another route.

The csv module only, no pandas and no code of the module. Route one: the table's five-minute solar rows, each interval's
start turned into a Pacific standard clock time with datetime (UTC less eight hours), kept when that clock year is 2025,
added by clock hour as exact decimals (MW x 5 / 60). Route two, for the MWh: the table's own day rows
(curtailed_solar_day_mwh, one for each Pacific day of 2025), which the module reads only to see that the year is whole.
Each headline number is printed beside the card's (docs/state/c910/modules/caiso_curtailment_hours/
caiso_curtailment_hours.json) and must match to the card's rounding. Exit 1 if one does not.
"""
import csv
import datetime as dt
import json
import os
import sys
from decimal import Decimal

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.abspath(os.path.join(HERE, "..", "..", "docs", "state", "c910", "modules", "caiso_curtailment_hours", "caiso_curtailment_hours.json"))
YEAR = 2025

hours = {}
local = system = Decimal(0)
day_rows = {}
other_freq = 0
with open(os.path.join(IN, "caiso_curtailment_intervals.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] != "caiso:ISO":
            continue
        if r["variable"] == "curtailed_solar_day_mwh":
            if r["ts_utc"][:4] == str(YEAR):
                day_rows[r["ts_utc"][:10]] = Decimal(r["value"])
            continue
        if not r["variable"].startswith("curtailed_solar_") or r["freq"] == "P1D":
            continue
        pst = dt.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=8)
        if pst.year != YEAR:
            continue
        if r["freq"] != "PT5M" or r["unit"] != "MW":
            other_freq += 1
            continue
        e = Decimal(r["value"]) * 5 / 60
        k = pst.replace(minute=0, second=0)
        hours[k] = hours.get(k, Decimal(0)) + e
        if "_local_" in r["variable"]:
            local += e
        elif "_system_" in r["variable"]:
            system += e
above = {k: v for k, v in hours.items() if v > 0}
in_year = (dt.datetime(YEAR + 1, 1, 1) - dt.datetime(YEAR, 1, 1)).days * 24
total = sum(above.values())
top = max(above, key=above.get)
mine = [("hours", len(above), 0), ("mwh", total, 0), ("share_hours_pct", Decimal(len(above)) / in_year * 100, 1), ("hours_in_period", in_year, 0),
        ("hours_over_1_mwh", sum(v > 1 for v in above.values()), 0), ("hours_at_most_001_mwh", sum(v <= Decimal("0.01") for v in above.values()), 0),
        ("local_mwh", local, 0), ("system_mwh", system, 0), ("top_hour_mwh", above[top], 0)]
with open(CARD, encoding="utf-8") as f:
    card = json.load(f)
print("question:", card["question"])
print("card:", card["subtitle"])
print(f"rows of {YEAR} (Pacific standard time) that are not five-minute MW rows: {other_freq}")
bad = 0
for key, value, nd in mine:
    c = card["numbers"][key]
    ok = round(float(c), nd) == round(float(value), nd)
    bad += not ok
    print(f"{key}: card {round(float(c), nd):,.{nd}f} | by hand {round(float(value), nd):,.{nd}f} | {'match' if ok else 'DIFFERENT'}")
ok = card["numbers"]["top_hour_pst"] == top.strftime("%Y-%m-%d %H:00")
bad += not ok
print(f"top_hour_pst: card {card['numbers']['top_hour_pst']} | by hand {top.strftime('%Y-%m-%d %H:00')} | {'match' if ok else 'DIFFERENT'}")
days_sum = sum(day_rows.values())
ok = len(day_rows) == in_year // 24 and round(float(days_sum)) == round(float(card["numbers"]["mwh"]))
bad += not ok
print(f"route two, the table's day rows of {YEAR}: {len(day_rows)} days (the year has {in_year // 24}), {float(days_sum):,.3f} MWh | card "
      f"{card['numbers']['mwh']:,.3f} MWh | {'match to the MWh' if ok else 'DIFFERENT'}")
by_clock = {}
for k in above:
    by_clock[k.hour] = by_clock.get(k.hour, 0) + 1
print("the hours counted, by hour of the Pacific standard clock (hour: count):", ", ".join(f"{h:02d}: {by_clock[h]}" for h in sorted(by_clock)))
print(f"{len(mine) + 2 - bad} of {len(mine) + 2} match to the card's rounding")
sys.exit(1 if bad else 0)
