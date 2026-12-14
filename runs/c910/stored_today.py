"""Chain 910, part C: each stored Research answer (site/data/research/answers.json, built 10 December 2026) asked again
today through main's own engine on this machine's tables, and every number that differs.

    .venv\\Scripts\\python.exe runs\\c910\\stored_today.py > docs\\state\\c910\\stored_today.txt

No model (RESEARCH_GENERAL=off). The tables are runs/c910/in (hard links to the tables restored on 14 December). A
difference is not a fault of the stored card: it was right for the tables of its day. It says the card is a snapshot.
"""
import json
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

IN = os.path.join(ROOT, "runs", "c910", "in")
with open(os.path.join(ROOT, "site", "data", "research", "answers.json"), encoding="utf-8") as f:
    stored = json.load(f)
cards = stored["cards"]
cards = list(cards.values()) if isinstance(cards, dict) else cards
print("stored answers built", stored.get("computed_at"), "| asked again on 14 December 2026 on", IN)


def same(a, b):
    try:
        return abs(float(a) - float(b)) <= max(1e-6, 1e-9 * abs(float(b)))
    except (TypeError, ValueError):
        return str(a) == str(b)


for i, c in enumerate(cards):
    q = c.get("question")
    with tempfile.TemporaryDirectory() as out:
        now = engine.answer(q, in_dir=IN, out_dir=out, checks=True, log=lambda *a: None)
    print()
    print(f"CARD {i} ({c.get('id')}): {q}")
    if c.get("id") == "research_refusal" or now.get("id") == "research_refusal":
        print("  stored:", c.get("id"), "| today:", now.get("id"), "|", (now.get("refusal") or "").split(" The questions it answers today:")[0][:300])
        continue
    a, b = c.get("numbers") or {}, now.get("numbers") or {}
    diff = [(k, a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if not same(a.get(k), b.get(k))]
    print("  stored sentence:", c.get("subtitle"))
    print("  today's sentence:", now.get("subtitle"))
    print("  numbers:", len(a), "stored,", len(b), "today,", len(diff), "differ; python all matched today:", (now.get("reproduced") or {}).get("python_all_matched"))
    for k, x, y in diff:
        print(f"    {k}: stored {x} | today {y}")
    for x, y in zip(c.get("table_lines") or [], now.get("table_lines") or []):
        if x.get("read") != y.get("read"):
            print(f"    read day of {x.get('table')}: stored {x.get('read')} | today {y.get('read')}")
