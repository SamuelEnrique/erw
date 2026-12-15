"""Chain 910 (session 23070): every stored question (the question sets in warehouse/analysis/research/*.json) that the new listed split
(engine._sides_listed) splits for the answer it is picked by. Usage: listed_scan.py (run from the worktree's root, RESEARCH_GENERAL=off)."""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join("warehouse", "analysis", "research"))
import engine  # noqa: E402

seen = 0
for path in sorted(glob.glob(os.path.join("warehouse", "analysis", "research", "*.json"))):
    try:
        items = json.load(open(path, encoding="utf-8"))
    except (ValueError, OSError):
        continue
    if isinstance(items, dict):
        items = items.get("questions") or []
    for it in items if isinstance(items, list) else []:
        q = it.get("question") if isinstance(it, dict) else None
        if not q:
            continue
        seen += 1
        mod = engine.pick(q)[0]
        if mod is None or not engine._side_groups(mod):
            continue
        if engine._sides_listed(q, engine._side_groups(mod)) is not None and engine._sides_from(q, engine._side_groups(mod)) is None:
            print(f"{os.path.basename(path)}:{it.get('id')}: {mod.NAME}: {q}")
print(f"questions read: {seen}")
