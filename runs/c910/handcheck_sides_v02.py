"""Chain 910, builder 4 (session 23014): hand check of the side-by-side card for the thirty's v02, by another route.

    python runs/c910/handcheck_sides_v02.py

"How many MW of battery storage are active in ERCOT's interconnection queue, against solar and against gas?" The card
asks queue_mw once a fuel. Here, with the csv module only and no code of the answer or the engine: ERCOT's queue report
as the warehouse holds it (ercot_interconnection_queue), the rows whose status is active, grouped by the report's own
fuel_technology value; each value is put under a side by the fuel the report writes before the dash ("Gas - ...",
"Solar - ...") or, for batteries, by its one value ("Other - Battery Energy Storage"); capacity summed as decimals.
Printed beside the card's numbers (docs/state/c910/modules/sides/v02_card.json). Exit 1 when a figure does not match.
"""
import csv
import json
import os
import sys
from collections import defaultdict
from decimal import Decimal

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = "C:/Users/lossa/Documents/erw/runs/c910/in/ercot_interconnection_queue.csv"
SIDE_OF = {"battery_storage": lambda t: t == "Other - Battery Energy Storage", "solar": lambda t: t.split(" - ")[0] == "Solar",
           "gas": lambda t: t.split(" - ")[0] == "Gas"}

with open(os.path.join(WT, "docs", "state", "c910", "modules", "sides", "v02_card.json"), encoding="utf-8") as f:
    card = json.load(f)
by = defaultdict(lambda: [0, Decimal(0)])
with open(TABLE, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    i_status, i_tech, i_mw, i_report = head.index("status"), head.index("fuel_technology"), head.index("capacity_mw"), head.index("vintage")
    reports = set()
    for r in rows:
        reports.add(r[i_report])
        if r[i_status] == "active":
            by[r[i_tech]][0] += 1
            by[r[i_tech]][1] += Decimal(r[i_mw] or "0")
print("ERCOT's queue report held:", ", ".join(sorted(reports)))
print("active requests by the report's own fuel_technology value:")
for t in sorted(by):
    side = next((s for s, rule in SIDE_OF.items() if rule(t)), "(no side of the question)")
    print(f"  {by[t][0]:5d} requests  {by[t][1]:>12} MW  {t}  ->  {side}")
ok = True
mw = {}
print()
for side, rule in SIDE_OF.items():
    k = sum(v[0] for t, v in by.items() if rule(t))
    mw[side] = sum((v[1] for t, v in by.items() if rule(t)), Decimal(0))
    c_k, c_mw = card["numbers"][f"{side}_projects"], card["numbers"][f"{side}_mw"]
    same = k == c_k and abs(float(mw[side]) - c_mw) < 0.005
    ok = ok and same
    print(f"{side}: by hand {k} requests, {mw[side]} MW | card {c_k} requests, {c_mw} MW | {'match' if same else 'DIFFER'}")
apart = max(mw.values()) - min(mw.values())
same = abs(float(apart) - card["numbers"]["sides_apart"]) < 0.005
ok = ok and same
print(f"largest less smallest: by hand {apart} MW ({max(mw, key=mw.get)} less {min(mw, key=mw.get)}) | card sides_apart {card['numbers']['sides_apart']} MW | "
      f"{'match' if same else 'DIFFER'}")
print("the card's sentence:", card["subtitle"])
print("the card's paragraph begins:", card["why"].split("\n\n")[0])
print("RESULT:", "every figure matches" if ok else "A FIGURE DIFFERS")
sys.exit(0 if ok else 1)
