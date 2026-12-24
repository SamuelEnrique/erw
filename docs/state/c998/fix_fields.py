#!/usr/bin/env python3
"""Chain 998: the bookkeeping fields of a fill's events in the store's form: parties a string, law true or false. No claim, page or word changes.
    fix_fields.py FILL.json"""
import json
import sys

p = sys.argv[1]
f = json.load(open(p, encoding="utf-8"))
n = 0
for e in f["events"]:
    was = (e.get("parties"), e.get("law"))
    is_law = str(e.get("kind", "")).startswith("law,") if not isinstance(e.get("law"), bool) else e["law"]
    if isinstance(e.get("parties"), list):
        e["parties"] = "; ".join(e["parties"])
    if not e.get("parties"):
        e["parties"] = "; ".join(x for x in (e.get("publisher"), e.get("law") if isinstance(e.get("law"), str) else "") if x)
    e["law"] = is_law
    n += (e["parties"], e["law"]) != was
with open(p, "w", encoding="utf-8", newline="\n") as o:
    o.write(json.dumps(f, indent=1, ensure_ascii=False) + "\n")
print(n, "events put in form")
