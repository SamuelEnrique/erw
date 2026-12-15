"""Chain 910, builder 3: the hand check of queue_outcomes by another route.

The csv module only, no pandas and no code of the module. The card reads the ERW's `status` and `capacity_mw`; this reads
Berkeley Lab's own `q_status` ("operational", "withdrawn") and adds `mw_1` + `mw_2` + `mw_3` itself, from the table's
file, for the region ERCOT. Each headline number is printed beside the card's (docs/state/c910/modules/queue_outcomes/
queue_outcomes.json) and must match to the card's rounding. Exit 1 if one does not.
"""
import csv
import json
import os
import sys
from decimal import Decimal

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.abspath(os.path.join(HERE, "..", "..", "docs", "state", "c910", "modules", "queue_outcomes", "queue_outcomes.json"))

count = {}
mw = {}
with open(os.path.join(IN, "lbnl_interconnection_queue.csv"), encoding="utf-8", newline="") as f:
    lines = (line for line in f if not line.startswith("# "))      # the header comment lines; a data row begins with its entity id
    for r in csv.DictReader(lines):
        if r["region"] != "ERCOT":
            continue
        s = r["q_status"]
        count[s] = count.get(s, 0) + 1
        mw[s] = mw.get(s, Decimal(0)) + sum(Decimal(r[k]) for k in ("mw_1", "mw_2", "mw_3") if r[k].strip())

op, wd = count["operational"], count["withdrawn"]
left = op + wd
mw_op, mw_wd = mw["operational"], mw["withdrawn"]
mine = [("left", left, 0), ("operating", op, 0), ("withdrawn", wd, 0),
        ("operating_share_pct", op / left * 100, 1), ("withdrawn_share_pct", wd / left * 100, 1),
        ("operating_mw", float(mw_op), 0), ("withdrawn_mw", float(mw_wd), 0), ("left_mw", float(mw_op + mw_wd), 0),
        ("operating_mw_share_pct", float(mw_op / (mw_op + mw_wd) * 100), 1), ("withdrawn_mw_share_pct", float(mw_wd / (mw_op + mw_wd) * 100), 1),
        ("active", count.get("active", 0), 0), ("suspended", count.get("suspended", 0), 0),
        ("still_mw", float(mw.get("active", 0) + mw.get("suspended", 0)), 0)]
with open(CARD, encoding="utf-8") as f:
    card = json.load(f)
print("question:", card["question"])
print("card:", card["subtitle"])
print("q_status counts in the file, region ERCOT:", dict(sorted(count.items())))
bad = 0
for key, value, nd in mine:
    c = card["numbers"][key]
    ok = round(float(c), nd) == round(float(value), nd)
    bad += not ok
    print(f"{key}: card {round(float(c), nd):,.{nd}f} | by hand {round(float(value), nd):,.{nd}f} | {'match' if ok else 'DIFFERENT'}")
print(f"{len(mine) - bad} of {len(mine)} match to the card's rounding")
sys.exit(1 if bad else 0)
