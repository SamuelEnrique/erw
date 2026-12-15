"""Chain 910 (session 23099): every stored question read side by side (engine.sides_named on its picked answer) that holds "which" and a
comparative but no word of difference or change: the questions whose first sentence now names the larger side. Usage (from the worktree
root, RESEARCH_GENERAL=off): which_sides.py"""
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
        items = json.load(open(path, encoding="utf-8"))
    except (ValueError, OSError):
        continue
    if isinstance(items, dict):
        items = items.get("questions") or []
    for i, it in enumerate(items if isinstance(items, list) else []):
        q = it.get("question") if isinstance(it, dict) else None
        if not q:
            continue
        mod, _ = engine.pick(q)
        if not mod:
            continue
        try:
            named = engine.sides_named(q, mod)
        except Exception as e:      # a side reading that raises is listed, not hidden
            print(f"{os.path.basename(path)}:{it.get('id', i)}\tERROR {e!r}")
            continue
        low = q.lower()
        if named and engine.WHICH.search(low) and engine.COMPARATIVE.search(low) and not (engine.DIFFERENCE.search(low) or engine.CHANGE.search(low)):
            n += 1
            print(f"{os.path.basename(path)}:{it.get('id', i)}\t{mod.NAME}\t{q}")
print(f"questions whose first sentence now names the larger side: {n}")
