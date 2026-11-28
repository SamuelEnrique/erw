# Session 11411: print a few public rows' words (label, unit, basis, formula, source, last date), by id or by group.
#   python show_rows.py <id or group:NAME> [...]
import json
import os
import sys

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site")
B = json.load(open(os.path.join(SITE, "data", "board.json"), encoding="utf-8"))
HELD = ("nyiso", "isone", "miso", "pjm")
for a in sys.argv[1:]:
    if a.startswith("group:"):
        rows = [r for r in B["rows"] if r["group"] == a[6:]][:3]
    else:
        rows = [r for r in B["rows"] if r["id"] == a]
    for r in rows:
        if r["id"].startswith(HELD):
            print(r["id"], "held: not printed")
            continue
        print(r["id"], "|", r.get("label"), "|", r.get("at"), "|", r.get("unit"), "| freq", r.get("freq"), "| status", r.get("status"))
        for k in ("basis", "formula", "note"):
            if r.get(k):
                print("   ", k, ":", r[k])
        if r.get("source") is not None:
            print("    source:", B["sources"][r["source"]])
        if r.get("last"):
            print("    last:", r["last"], "held:", r.get("held"))
