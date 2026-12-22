"""Chain 975: what the store lacks now, computed from the store itself, one line a cell, with what was tried.
Usage: missing.py [KEY ...] > docs/state/c975/todo/missing.md"""
import glob
import json
import os
import sys

S = "warehouse/thesis/lists/store"
keys = sys.argv[1:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(S + "/companies/*.json"))]
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
ok = lambda c: isinstance(c, dict) and bool(c.get("checked"))      # noqa: E731
print("# What the store lacks\n")
for k in keys:
    comp = json.load(open(f"{S}/companies/{k}.json", encoding="utf-8"))
    year = json.load(open(f"{S}/events/{k}.json", encoding="utf-8")) if os.path.exists(f"{S}/events/{k}.json") else {"events": []}
    print(f"## {k}\n")
    for c in comp.get("companies") or []:
        gone = [x for x in ("role", "status") if not ok(c.get(x))]
        gone += [x for x in ("owner", "round") if not (ok(c.get(x)) or (isinstance(c.get(x), dict) and c[x].get("applies") is False and ok(c.get("status"))))]
        if (c.get("status") or {}).get("value") == "Public":
            gone = [x for x in gone if x in ("role",)]
        if gone:
            print(f"- {c['name']}: {', '.join(gone)}")
    for p in comp.get("plants") or []:
        if not ok(p.get("owner")):
            print(f"- plant {p.get('plant')}: owner")
    for e in year["events"]:
        if not ok(e.get("state")):
            print(f"- event {e['date']} \"{e['what'][:130]}\": where it stands now")
    print()
