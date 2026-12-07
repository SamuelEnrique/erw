"""D6 peek: the shape (keys only, no figure) of the files the census reads. Read-only."""
import json
import os

ROOT = "C:/Users/Shared/Documents/erw-w2"


def shape(o, depth=0, maxd=3):
    if isinstance(o, dict):
        if depth >= maxd:
            return "{" + ",".join(sorted(o)[:12]) + "}"
        return {k: shape(v, depth + 1, maxd) for k, v in list(o.items())[:40]}
    if isinstance(o, list):
        return [f"list of {len(o)}", shape(o[0], depth + 1, maxd)] if o else []
    return type(o).__name__


for rel in ("docs/analysis/2026-W45/results.json", "docs/analysis/2026-W49/results.json", "docs/analysis/2026-W45/chart_of_the_week.json",
            "docs/analysis/gallery/index.json", "docs/analysis/templates.json", "site/data/findings/impact_study.json"):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        print(rel, "MISSING")
        continue
    with open(p, encoding="utf-8") as f:
        o = json.load(f)
    print("==", rel)
    print(json.dumps(shape(o), indent=1)[:2600])

with open(os.path.join(ROOT, "site/data/findings/catalogue.json"), encoding="utf-8") as f:
    cat = json.load(f)
print("== catalogue.json", type(cat).__name__, (sorted(cat)[:10] if isinstance(cat, dict) else len(cat)))
items = cat if isinstance(cat, list) else cat.get("findings") or cat.get("cards") or cat.get("items") or []
for it in items:
    if isinstance(it, dict) and it.get("id") == "impact_study":
        print(json.dumps(shape(it, maxd=4), indent=1)[:2500])
        inp = it.get("inputs") or {}
        for k in ("series", "control", "event", "window"):
            if k in inp:
                print("  input", k, "default =", inp[k].get("default"), "| words of default =", (inp[k].get("words") or {}).get(str(inp[k].get("default"))))
