"""Chain 940 (session 26023): mend 20 of runs/c925/large_load_rows.py, from reading by eye every kept row whose stage
came from the figure before it (107 rows of table19, runs/c940/inherit_fig.csv; 12 not right). Two thresholds:
- Oncor's "Other Large Loads refers to requests over 100MW" (the capacity-requests rule of mend 15, widened to any
  requests);
- CenterPoint's "lower (<75MW) transmission demand growth": a figure after "(<" is a bound.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader20.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.search(r"\\bcapacity requests? (?:over|above|exceeding|greater than)\\s*$", before, re.I):\n',
     '    if re.search(r"\\b(?:capacity )?requests? (?:over|above|exceeding|greater than)\\s*$|\\(\\s*[<>]\\s*$", before, re.I):  # 26023: any requests, "(<75MW)"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 20: {len(EDITS)} edit")
