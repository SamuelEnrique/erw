"""Chain 910: each stored Research card's question (site/data/research/answers.json, as main holds it) asked through this
branch's engine with no model: is it still picked by the answer that stored it, and still answered?

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\stored_after_mends.py
"""
import json
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

data = json.load(open(os.path.join(WT, "site", "data", "research", "answers.json"), encoding="utf-8"))
cards = data["answers"] if isinstance(data, dict) and "answers" in data else data.get("cards", data) if isinstance(data, dict) else data
moved = 0
for c in cards:
    q, was = c.get("question") or (c.get("params") or {}).get("question"), c.get("id")
    if not q:
        continue
    with tempfile.TemporaryDirectory() as out:
        now = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    same = now["id"] == was
    moved += not same
    print(("same " if same else "MOVED"), was, "->", now["id"], "| reproduced", (now.get("reproduced") or {}).get("python_all_matched"), "|", q[:110])
    if not same:
        print("      ", (now.get("refusal") or now.get("subtitle") or "")[:300])
print("stored cards asked:", len(cards), "| answered by another answer or refused now:", moved)
