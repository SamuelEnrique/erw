"""Chain 940 (session 26015): two faults among the rows Part B's filings added.
  - Avista's 8-K of 2 June 2026: "with a pathway to expand to 500 MW by 2032, subject to further evaluation, regulatory
    review and the execution of definitive agreements": agreements a sentence makes a condition are not the stage.
  - Duke's slides of 17 November 2026: "Minimum 15-year contract terms for data centers > 100 MW": a threshold.
    python -I runs/c940/mend_reader11.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    ('    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\\b(?:to be|expect(?:ed|s)? to)\\s+$", pre, re.I):\n'
     '        return True  # session 26008\n',
     '    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\\b(?:to be|expect(?:ed|s)? to)\\s+$", pre, re.I):\n'
     '        return True  # session 26008\n'
     '    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\\bsubject to\\b[^.;]{0,80}?\\b(?:the )?(?:execution|negotiation|signing) of\\s+(?:\\w+\\s+){0,2}$",\n'
     '                                                         text[max(0, mm.start() - 120):mm.start()], re.I):\n'
     '        return True  # session 26015: "subject to ... the execution of definitive agreements" (Avista)\n'),
    ('THRESH_GT = re.compile(r"(?:stud(?:y|ies)|loads?|customers?|requests?|projects?|sites?|facilit\\w+)\\s*(?:>|>=|\\u2265)\\s*$", re.I)',
     'THRESH_GT = re.compile(r"(?:stud(?:y|ies)|loads?|customers?|requests?|projects?|sites?|facilit\\w+|cent(?:er|re)s?)\\s*(?:>|>=|\\u2265)\\s*$", re.I)  # 26015: "data centers > 100 MW"'),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    if s.count(old) != 1:
        raise SystemExit(f"edit not applied: {s.count(old)} matches of {old[:70]!r}")
    s = s.replace(old, new)
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS)} edits applied")
