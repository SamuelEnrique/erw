"""Chain 910 (session 23083): for every stored question (warehouse/analysis/research/*.json), the answer picked and the sides the engine
names for it ("-" when none), one line each, sorted by file and id, for a diff before and after a change to engine.sides_named.
Usage (from the worktree root, RESEARCH_GENERAL=off): sides_scan.py"""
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
        mod, _why = engine.pick(q["question"])
        if mod is None:
            continue
        named = engine.sides_named(q["question"], mod)
        sides = "|".join(s for s, _ in named) if named else "-"
        print(f"{os.path.basename(path)} {q.get('id', '?')} {mod.NAME} {sides}")
print(f"questions read: {n}")
