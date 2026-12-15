"""Chain 910 (session 23092): every stored question that engine.pick gives to q_hub_price_year, with what month_asked reads in it
(an empty {} when no month is asked, so the card is as before). Usage (from the worktree root, RESEARCH_GENERAL=off): month_asked_scan.py"""
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join("warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_hub_price_year as hp  # noqa: E402

for path in sorted(glob.glob(os.path.join("warehouse", "analysis", "research", "*.json"))):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except (ValueError, OSError):
        continue
    items = data.get("questions", data) if isinstance(data, dict) else data
    for q in items if isinstance(items, list) else []:
        if isinstance(q, dict) and q.get("question"):
            mod, _ = engine.pick(q["question"])
            if mod is not None and mod.NAME == "hub_price_year":
                print(f"{os.path.basename(path)} {q.get('id')} {hp.month_asked(q['question'])} | {q['question']}")
