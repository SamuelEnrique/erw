"""Chain 910 (session 23100): every stored question read side by side whose card now changes: a percent asked of two sides (sides_pct),
or years set side by side on an answer that names its place (SIDE_PLACE). Usage (from the worktree root, RESEARCH_GENERAL=off): pct_sides.py"""
import glob
import json
import os
import re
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
        if not named:
            continue
        why = []
        if len(named) == 2 and engine.PERCENT_ASKED.search(q.lower()):
            why.append("percent")
        if hasattr(mod, "SIDE_PLACE") and all(re.fullmatch(r"(?:19|20)\d\d", lab) for lab, _ in named):
            why.append("place beside the years")
        if why:
            n += 1
            print(f"{os.path.basename(path)}:{it.get('id', i)}\t{mod.NAME}\t{', '.join(why)}\t{q}")
print(f"questions whose side-by-side card changes: {n}")
