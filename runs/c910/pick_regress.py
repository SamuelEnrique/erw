"""Chain 910, part C: does a new answer module take a question that another answer, or a refusal, had before?

    .venv\\Scripts\\python.exe runs\\c910\\pick_regress.py --record     (once, before any new module exists)
    .venv\\Scripts\\python.exe runs\\c910\\pick_regress.py              (after: prints every question whose pick moved)

For every question of the sixty, the twenties and the stored answers (their files in the research worktree), the
written answer engine.pick chooses, or why none does. No table is opened and no model is called
(RESEARCH_GENERAL=off). The record is docs/state/c910/pick_baseline.json in the main copy.
"""
import glob
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WT = os.path.abspath(os.path.join(ROOT, "..", "erw-c910-research"))
R = os.path.join(WT, "warehouse", "analysis", "research")
BASE = os.path.join(ROOT, "docs", "state", "c910", "pick_baseline.json")
sys.path.insert(0, R)
import engine  # noqa: E402


def questions():
    out = []
    for p in sorted(glob.glob(os.path.join(R, "sixty_c840.json")) + glob.glob(os.path.join(R, "twenty_c840*.json"))):
        if p.endswith("_results.json") or p.endswith("_checks.json"):
            continue
        with open(p, encoding="utf-8") as f:
            j = json.load(f)
        for q in j.get("questions", []):
            out.append((os.path.basename(p)[:-5] + ":" + str(q.get("id")), q["question"]))
    with open(os.path.join(WT, "site", "data", "research", "answers.json"), encoding="utf-8") as f:
        a = json.load(f)
    for i, q in enumerate(a.get("questions", [])):
        out.append((f"stored:{i}", q if isinstance(q, str) else q.get("question")))
    for i, q in enumerate(a.get("refusals", [])):
        out.append((f"stored_refusal:{i}", q if isinstance(q, str) else q.get("question")))
    return out


def picked(q):
    m, why = engine.pick(q)
    return m.NAME if m else "none (" + why[0] + ")"


now = {k: {"question": q, "pick": picked(q)} for k, q in questions()}
if "--record" in sys.argv:
    with open(BASE, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"_about": "Chain 910: engine.pick on every earlier test question, recorded before any module of this chain existed "
                             "(the research worktree at db94d3b1b plus the names added to engine.MODULES, none with a file).",
                   "modules": len(engine.MODULES), "picks": now}, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("recorded", len(now), "questions;", len(engine.MODULES), "modules")
    sys.exit(0)
with open(BASE, encoding="utf-8") as f:
    base = json.load(f)["picks"]
moved = [(k, base[k]["pick"], v["pick"], v["question"]) for k, v in now.items() if k in base and base[k]["pick"] != v["pick"]]
print("questions:", len(now), "| modules now:", len(engine.MODULES), "| picks that moved:", len(moved))
for k, was, is_, q in moved:
    print(f"MOVED {k}: {was} -> {is_}")
    print("      ", q)
new = [k for k in now if k not in base]
if new:
    print("questions not in the record:", new)
