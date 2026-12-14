"""Chain 910: the second twenty's m14: "what share of the MW reached operation" was led by the share of the projects
(the MW shares were computed and sat in the card's second paragraph). The first sentence now gives the measure asked.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_queue_outcomes_mw.py

Each old text must be there exactly once. No number changes: the same figures, the sentence in the order asked.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_queue_outcomes.py")
PAIRS = [
    ('def compute(in_dir=None, question=None):\n    grid, fuel, year = read_question(question)\n',
     '# chain 910 (the second twenty, m14): a question that asks the share "of the MW" is led by the MW shares, not by the count\'s\n'
     'BY_MW = re.compile(r"\\b(mw|gw|megawatts?|gigawatts?|capacity)\\b")\n\n\n'
     'def compute(in_dir=None, question=None):\n    grid, fuel, year = read_question(question)\n'),
    ('"fuel": fuel, "year": year, "no_year": no_year,\n',
     '"fuel": fuel, "year": year, "no_year": no_year,\n                  "by_mw": bool(BY_MW.search((question or "").lower())),\n'),
    ('           f"{fmt(n[\'withdrawn_share_pct\'], 1)}% had withdrawn (Berkeley Lab\'s Queued Up file)")\n',
     '           f"{fmt(n[\'withdrawn_share_pct\'], 1)}% had withdrawn (Berkeley Lab\'s Queued Up file)")\n'
     '    if meta.get("by_mw") and n["operating_mw_share_pct"] is not None:\n'
     '        sub = (f"Of the {fmt(n[\'left_mw\'], 0)} MW of {what}{left_words(grid, year)} by the end of 2025, {fmt(n[\'operating_mw_share_pct\'], 1)}% "\n'
     '               f"had reached operation and {fmt(n[\'withdrawn_mw_share_pct\'], 1)}% had withdrawn, by MW; by count, "\n'
     '               f"{fmt(n[\'operating_share_pct\'], 1)}% and {fmt(n[\'withdrawn_share_pct\'], 1)}% of {fmt(n[\'left\'], 0)} projects (Berkeley Lab\'s Queued Up file)")\n'),
]
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
bad = [(o[:60], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    raise SystemExit(f"not written: {bad}")
for o, n in PAIRS:
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("written:", len(PAIRS))
