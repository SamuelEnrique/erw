"""Chain 940 (session 26023): mend 38 of runs/c925/large_load_rows.py, from eye read 11 (seed 94011, table37).
- Sempra's slides of 2 April 2024 (Oncor): "Home to the 1,310 MW Samson ... Solar Energy Center - one of the 5 largest
  solar projects in America": a solar plant, not load (it was asked, from "pipeline" earlier in the slide; a Known
  limit). A figure whose words after it name a Solar or Wind Energy Center within a few words is not load. In
  table37 it reaches this row only.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader38.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.match(r"\\s*of other innovative structures\\b", after, re.I):\n',
     '    if re.match(r"\\s*[A-Z][\\w-]*\\b[^.;\\u2022]{0,45}\\b(?:Solar|Wind) Energy Center\\b", after):\n'
     '        return False, "a generation project, not load"  # session 26023 (eye read 11: Oncor\'s Samson Solar)\n'
     '    if re.match(r"\\s*of other innovative structures\\b", after, re.I):\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 38: {len(EDITS)} edits")
