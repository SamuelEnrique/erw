"""Chain 940 (session 26023): mend 24 of runs/c925/large_load_rows.py, from reading every slide row of the generic
reader whose stage is "in study" or "in service" (8 rows of table23, runs/c940/slide_stage.out; 2 not right):
- CenterPoint's footnote "the cumulative 10-year customer benefit from ... delivery charge reductions associated with
  connecting 10 gigawatts of new industrial load": what a quantity of load would do, not load stated.
(The other, Oncor's 10 GW energized in a grid of two quarters, is a slide's layout: not mended.)
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader24.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if SENSITIVITY.match(after):  # "+1 GW of new load reduces the average customer ... CAGR" (K4)\n',
     '    if SENSITIVITY.match(after) or re.search(r"\\b(?:benefits?|savings?|reductions?)\\b[^.;]{0,80}\\bassociated with (?:connecting|adding|serving)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        # session 26023 (slide_stage S1): "charge reductions associated with connecting 10 gigawatts" (CenterPoint)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 24: {len(EDITS)} edit")
