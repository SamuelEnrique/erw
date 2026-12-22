#!/usr/bin/env python3
"""Chain 975: what the store holds, niche by niche. INTERNAL. A cell counts as checked only when a second reader marked it right."""
import glob
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
S = os.path.join(ROOT, "warehouse", "thesis", "lists", "store")
ok = lambda x: isinstance(x, dict) and bool(x.get("checked"))      # noqa: E731
print("| Niche | Companies | Status | Owner | Round, or none applies | Every cell | Plants with an owner | Events | With their present state |\n|---|---|---|---|---|---|---|---|---|")
T = [0] * 10
for p in sorted(glob.glob(os.path.join(S, "companies", "*.json"))):
    k = os.path.basename(p)[:-5]
    c = json.load(open(p, encoding="utf-8"))
    cs, pl = c["companies"], c.get("plants") or []
    st = [ok(x.get("status")) for x in cs]
    ow = [ok(x.get("owner")) or (x.get("owner") or {}).get("applies") is False for x in cs]
    rd = [ok(x.get("round")) or (x.get("round") or {}).get("applies") is False for x in cs]
    e = os.path.join(S, "events", k + ".json")
    ev = json.load(open(e, encoding="utf-8"))["events"] if os.path.exists(e) else []
    a, b = sum(ok(x) for x in ev), sum(ok(x) and ok(x.get("state")) for x in ev)
    v = [len(cs), sum(st), sum(ow), sum(rd), sum(all(t) for t in zip(st, ow, rd)), sum(ok(x.get("owner")) for x in pl), len(pl), a, b, 0]
    T = [x + y for x, y in zip(T, v)]
    print(f"| {k} | {v[0]} | {v[1]} | {v[2]} | {v[3]} | {v[4]} | {v[5]} of {v[6]} | {v[7]} | {v[8]} |")
print(f"| all | {T[0]} | {T[1]} | {T[2]} | {T[3]} | {T[4]} | {T[5]} of {T[6]} | {T[7]} | {T[8]} |")
