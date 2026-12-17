"""Chain 910 (session 23089): for every stored question (warehouse/analysis/research/*.json), the pick and, when no answer is picked, the
kind of refusal and every reason it names, one line each, sorted by file and id: for a diff before and after a change to what the pick
refuses by name (all_picks.py prints the kind alone). Usage (from the worktree root, RESEARCH_GENERAL=off): why_scan.py"""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join("warehouse", "analysis", "research"))
import engine  # noqa: E402

n = 0
for path in sorted(glob.glob(os.path.join("warehouse", "analysis", "research", "*.json"))):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (ValueError, OSError):
        continue
    items = data.get("questions", data) if isinstance(data, dict) else data
    if not isinstance(items, list):
        continue
    for q in items:
        if not isinstance(q, dict) or not q.get("question"):
            continue
        n += 1
        mod, why = engine.pick(q["question"])
        if mod is not None:
            print(f"{os.path.basename(path)} {q.get('id', '?')} {mod.NAME}")
            continue
        kind, what = why if isinstance(why, tuple) and len(why) == 2 else ("?", why)
        reasons = " | ".join(str(x) for x in what) if isinstance(what, (list, tuple)) else str(what)
        print(f"{os.path.basename(path)} {q.get('id', '?')} none ({kind}) {reasons}")
print(f"questions read: {n}")
