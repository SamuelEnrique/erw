"""Chain 910: every stored question (the question sets in warehouse/analysis/research/*.json) picked by one named answer.
Usage: picked_by_scan.py <answer NAME> (run from the worktree's root, RESEARCH_GENERAL=off)."""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join("warehouse", "analysis", "research"))
import engine  # noqa: E402

want = sys.argv[1]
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
        if mod is not None and mod.NAME == want:
            print(f"{os.path.basename(path)}:{it.get('id')}: {q}")
print(f"questions read: {seen}")
