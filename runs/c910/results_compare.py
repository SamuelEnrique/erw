"""Chain 910: two results files of the same question set compared: the outcome, the answer and every number of each row.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\results_compare.py <before.json> <after.json>
"""
import json
import sys

a = {r["id"]: r for r in json.load(open(sys.argv[1], encoding="utf-8"))["rows"]}
b = {r["id"]: r for r in json.load(open(sys.argv[2], encoding="utf-8"))["rows"]}


def same(x, y):
    try:
        return abs(float(x) - float(y)) <= max(1e-6, 1e-9 * abs(float(y)))
    except (TypeError, ValueError):
        return str(x) == str(y)


diff = 0
for k in a:
    x, y = a[k], b[k]
    if (x["outcome"], x.get("answer")) != (y["outcome"], y.get("answer")):
        diff += 1
        print(f"{k}: {x['outcome']} {x.get('answer') or ''} -> {y['outcome']} {y.get('answer') or ''}")
        continue
    nx, ny = x.get("numbers") or {}, y.get("numbers") or {}
    bad = [key for key in sorted(set(nx) | set(ny)) if not same(nx.get(key), ny.get(key))]
    if bad:
        diff += 1
        print(f"{k}: numbers differ: " + "; ".join(f"{key} {nx.get(key)} -> {ny.get(key)}" for key in bad[:6]))
print(len(a), "questions;", diff, "differ;", sum(1 for r in b.values() if r["outcome"] == "answered"), "answered after,",
      sum(1 for r in b.values() if r.get("reproduced") is True), "reproduced")
