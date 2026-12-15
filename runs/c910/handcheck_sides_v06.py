"""Chain 910, builder 4 (session 23014): hand check of the side-by-side card for the thirty's v06, by another route.

    python runs/c910/handcheck_sides_v06.py

"How many MW of battery storage began operating in Texas in 2025, against California?" The card asks battery_capacity
once a state. Here, with the csv module only and no code of the answer or the engine: EIA-860M's operating generators
as the warehouse holds them (eia860m_operating_generators), the rows whose technology is "Batteries", whose state is TX
or CA and whose operating year is 2025; nameplate MW and energy capacity (MWh) summed as decimals, the rows and those
stating an energy capacity counted, the file's month read from the rows. Printed beside the card's numbers
(docs/state/c910/modules/sides/v06_card.json). Exit 1 when a figure does not match.
"""
import csv
import json
import os
import sys
from decimal import Decimal

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = "C:/Users/lossa/Documents/erw/runs/c910/in/eia860m_operating_generators.csv"
STATES = {"texas": "TX", "california": "CA"}

with open(os.path.join(WT, "docs", "state", "c910", "modules", "sides", "v06_card.json"), encoding="utf-8") as f:
    card = json.load(f)
want = {v: k for k, v in STATES.items()}
got = {k: {"generators": 0, "nameplate_mw": Decimal(0), "energy_mwh": Decimal(0), "with_energy": 0, "month": set()} for k in STATES}
with open(TABLE, encoding="utf-8", newline="") as f:
    rows = csv.reader(line for line in f if not line.startswith("#"))
    head = next(rows)
    i = {c: head.index(c) for c in ("technology", "state", "operating_year", "nameplate_mw", "energy_capacity_mwh", "vintage")}
    for r in rows:
        if r[i["technology"]] == "Batteries" and r[i["state"]] in want and r[i["operating_year"]].strip()[:4] == "2025":
            g = got[want[r[i["state"]]]]
            g["generators"] += 1
            g["nameplate_mw"] += Decimal(r[i["nameplate_mw"]])
            g["month"].add(r[i["vintage"]])
            if r[i["energy_capacity_mwh"]].strip():
                g["energy_mwh"] += Decimal(r[i["energy_capacity_mwh"]])
                g["with_energy"] += 1
ok = True
for side in STATES:
    g = got[side]
    g["month"] = ", ".join(sorted(g["month"]))
    print(f"{side} ({STATES[side]}), batteries whose operating year is 2025, in the file of {g['month']}:")
    for k in ("month", "generators", "nameplate_mw", "energy_mwh", "with_energy"):
        c = card["numbers"][f"{side}_{k}"]
        same = (g[k] == c) if k == "month" else abs(float(g[k]) - c) < 0.0006
        ok = ok and same
        print(f"   {k}: by hand {g[k]} | card {c} | {'match' if same else 'DIFFER'}")
mw = {s: got[s]["nameplate_mw"] for s in STATES}
apart = max(mw.values()) - min(mw.values())
same = abs(float(apart) - card["numbers"]["sides_apart"]) < 0.0006
ok = ok and same
print(f"largest less smallest: by hand {apart} MW ({max(mw, key=mw.get)} less {min(mw, key=mw.get)}) | card sides_apart {card['numbers']['sides_apart']} MW | "
      f"{'match' if same else 'DIFFER'}")
print("the card's sentence:", card["subtitle"])
print("the card's paragraph begins:", card["why"].split("\n\n")[0])
print("RESULT:", "every figure matches" if ok else "A FIGURE DIFFERS")
sys.exit(0 if ok else 1)
