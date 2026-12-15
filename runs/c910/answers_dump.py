"""Chain 910, part C: every stored answer of site/data/research/answers.json, laid out for an editor's read.

    .venv\\Scripts\\python.exe runs\\c910\\answers_dump.py > docs\\state\\c910\\stored_answers.txt

For each stored card: the question as typed, what the card says it answers, its sentence (subtitle), its paragraph
(why), its numbers, its callouts, its chart's kind and series names, its tables with publisher, license and read day,
the reproduction flags, and when it was computed. Standard library only.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
with open(os.path.join(ROOT, "site", "data", "research", "answers.json"), encoding="utf-8") as f:
    j = json.load(f)
print("built_by:", j.get("built_by"))
print("computed_at:", j.get("computed_at"))
qs = j.get("questions")
print("questions:", len(qs) if hasattr(qs, "__len__") else qs)
if isinstance(qs, list):
    for q in qs:
        print("  Q", json.dumps(q, ensure_ascii=False)[:400])
rf = j.get("refusals")
print("refusals:", len(rf) if hasattr(rf, "__len__") else rf)
if isinstance(rf, list):
    for r in rf:
        print("  R question:", (r.get("question") if isinstance(r, dict) else r))
        if isinstance(r, dict):
            print("    refusal:", (r.get("refusal") or "")[:500])
cards = j.get("cards")
items = cards.items() if isinstance(cards, dict) else enumerate(cards)
print("cards:", len(cards))
for k, c in items:
    print()
    print("=" * 100)
    print("CARD", k, "| id", c.get("id"), "| computed", c.get("computed_at"))
    print("question:", c.get("question"))
    print("answers :", c.get("answers"))
    print("title   :", c.get("title"))
    print("sentence:", c.get("subtitle"))
    print("why     :", c.get("why"))
    print("numbers :", json.dumps(c.get("numbers"), ensure_ascii=False))
    for co in c.get("callouts") or []:
        print("callout :", json.dumps(co, ensure_ascii=False))
    ch = c.get("chart") or {}
    print("chart   :", ch.get("kind"), "| x", (ch.get("x") or [])[:3], "...", (ch.get("x") or [])[-2:], "| x_label", ch.get("x_label"),
          "| series", [(s.get("name"), s.get("unit"), len(s.get("values") or [])) for s in ch.get("series") or []])
    for t in c.get("table_lines") or []:
        print("table   :", json.dumps(t, ensure_ascii=False))
    print("rows    :", c.get("rows_count"), "| csv", c.get("csv_name"))
    rp = c.get("reproduced") or {}
    print("python  : all matched", rp.get("python_all_matched"), "| numbers printed", len(rp.get("python") or []), "| stata:", rp.get("stata"))
    print("footnote:", (c.get("footnote") or "")[:700])
    print("source  :", c.get("source_line"))
