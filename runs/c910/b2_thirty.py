"""Builder 2: engine.pick on each of the thirty (thirty_c910.json). No table is opened and no model is called."""
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

MINE = {"battery_month_revenue": "l01", "ercot_as_price_year": "l05", "battery_fleet_years": "i01"}
with open(os.path.join(WT, "warehouse", "analysis", "research", "thirty_c910.json"), encoding="utf-8") as f:
    thirty = json.load(f)["questions"]
bad = 0
for q in thirty:
    m, why = engine.pick(q["question"])
    name = m.NAME if m else "none (" + why[0] + ")"
    flag = ""
    if name in MINE:
        flag = "  <- mine, as meant" if MINE[name] == q["id"] else "  <- MINE, NOT MEANT"
        bad += 0 if MINE[name] == q["id"] else 1
    print(f"{q['id']} {name:32s} {q['question'][:110]}{flag}")
print("questions of the thirty taken by one of the three modules that were not written for it:", bad)
sys.exit(1 if bad else 0)
