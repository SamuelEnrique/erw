"""Chain 910 (session 23118): every stored question (warehouse/analysis/research/*.json) the last NOT_HELD_RE pattern matches, on engine.words.
Run from the worktree root."""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join("warehouse", "analysis", "research"))
import engine  # noqa: E402
import engine_places as ep  # noqa: E402

import re as _re
rx = _re.compile("|".join("(?:" + p.pattern + ")" for p, _ in ep.NOT_HELD_RE[-2:]))
n = 0
for path in sorted(glob.glob(os.path.join("warehouse", "analysis", "research", "*.json"))):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except ValueError:
        continue
    items = data.get("questions", []) if isinstance(data, dict) else data
    for i, it in enumerate(items):
        q = it.get("question") if isinstance(it, dict) else None
        if not q:
            continue
        n += 1
        if rx.search(engine.words(q)):
            print(f"{os.path.basename(path)}:{it.get('id', i)}\texpect {it.get('expect')}\t{q}")
print("questions read:", n)
