"""Chain 890 (session 17809): Research's gate, before and after rows RT8 and RT9. Every question of the written question
sets (warehouse/analysis/research/sixty_c840.json and the six twenty_c840*.json) and of site/data/research/answers.json is
given to engine.pick(), and what it gives (the written answer's module, or the kind of refusal and its words) is written
to a JSON file; a second run after the change is compared with the first. No model, no table read.

    .venv/Scripts/python.exe runs/c890/pick_baseline.py runs/c890/pick_before.json
    .venv/Scripts/python.exe runs/c890/pick_baseline.py runs/c890/pick_after.json runs/c890/pick_before.json
"""
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RES = os.path.join(ROOT, "warehouse", "analysis", "research")
sys.path.insert(0, RES)
import engine  # noqa: E402


def corpus():
    qs = []
    for f in sorted(glob.glob(os.path.join(RES, "sixty_c840.json")) + glob.glob(os.path.join(RES, "twenty_c840*.json"))):
        if f.endswith("_results.json"):
            continue
        for q in json.load(open(f, encoding="utf-8")).get("questions", []):
            qs.append(q["question"])
    ans = os.path.join(ROOT, "site", "data", "research", "answers.json")
    if os.path.exists(ans):
        def walk(v):
            if isinstance(v, dict):
                for k, x in v.items():
                    if k == "question" and isinstance(x, str):
                        qs.append(x)
                    else:
                        walk(x)
            elif isinstance(v, list):
                for x in v:
                    walk(x)
        walk(json.load(open(ans, encoding="utf-8")))
    return sorted(set(qs))


out = {}
for q in corpus():
    mod, why = engine.pick(q)
    out[q] = [getattr(mod, "__name__", None), why[0], why[1] if why[0] != "matched" else None]
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, sort_keys=True)
print(json.dumps({"questions": len(out), "written": sys.argv[1]}))
if len(sys.argv) > 2:
    before = json.load(open(sys.argv[2], encoding="utf-8"))
    changed = {q: {"before": before.get(q), "after": out[q]} for q in out if before.get(q) != out[q]}
    print(json.dumps({"changed": len(changed)}))
    for q, d in changed.items():
        print(json.dumps({"question": q, **d}))
