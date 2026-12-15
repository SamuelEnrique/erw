"""Chain 910 (session 23097): every stored question whose picked answer now reads sides from "A or B" (engine._sides_or) where no
earlier reading gave sides, one line each. Usage (from the worktree root, RESEARCH_GENERAL=off): or_sides.py"""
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
        if not mod or getattr(mod, "SIDE_NUMBER", None) is None:
            continue
        groups = engine._side_groups(mod)
        if not groups:
            continue
        before = engine._sides_from(q, groups) or engine._sides_listed(q, groups) or engine._sides_between(q, groups)
        got = engine._sides_or(q, groups)
        if before is None and got:
            n += 1
            print(f"{os.path.basename(path)}:{it.get('id', i)}\t{mod.NAME}\t{q}\t{[s for s, _ in got]}")
print(f"questions now read as sides by 'or': {n}")
