"""Chain 910 (session 23157): like all_picks.py, but a refusal at the pick also prints its reasons, so that a diff before and after a change
to the not-held phrases shows every question whose reasons moved. Usage (from the worktree root, RESEARCH_GENERAL=off): all_reasons.py"""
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
        n += 1
        mod, why = engine.pick(q)
        got = mod.NAME if mod else f"none ({why[0]}: {' | '.join(str(x)[:90] for x in (why[1] or []))})"
        print(f"{os.path.basename(path)}:{it.get('id', i)}\t{got}\t{q}")
print(f"questions read: {n}")
