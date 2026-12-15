"""Chain 910, part C: the rows behind the stored answers with few rows, and each refusal's words.

    .venv\\Scripts\\python.exe runs\\c910\\answers_rows.py >> docs\\state\\c910\\stored_answers.txt
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
with open(os.path.join(ROOT, "site", "data", "research", "answers.json"), encoding="utf-8") as f:
    j = json.load(f)
cards = j["cards"]
cards = list(cards.values()) if isinstance(cards, dict) else cards
print()
print("#" * 100)
print("ROWS of the cards with at most 12 rows, and the refusals' words (runs/c910/answers_rows.py)")
for c in cards:
    if c.get("id") == "research_refusal":
        print()
        print("REFUSAL to:", c.get("question"))
        print("  ", (c.get("refusal") or "")[:900])
        continue
    rows = c.get("rows") or []
    if len(rows) <= 12:
        print()
        print("ROWS", c.get("id"))
        for r in rows:
            print("  ", json.dumps(r, ensure_ascii=False))
