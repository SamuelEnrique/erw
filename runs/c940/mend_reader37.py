"""Chain 940 (session 26023): mend 37 of runs/c925/large_load_rows.py, two more Known limits, each narrow.
- AES's 10-K of 28 February 2022: "In 2021, we signed a total of approximately 2 GW of other innovative structures with
  various customers on a bilateral basis": power AES sells under contract, not load (it was not stated).
- Portland General Electric's slides of 26 April 2024: "PGE produced a maximum output of more than 1 gigawatt of wind
  energy on February 26, 2024 1 GW Load growth Intel ...": the "1 GW" is the slide's label of that wind output, not a
  load (it took "study" from later in the slide).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader37.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.match(r"\\s*(?:Not included in plan|Visible opportunity beyond the plan)\\b", after, re.I) and \\\n',
     '    if re.match(r"\\s*of other innovative structures\\b", after, re.I):\n'
     '        return False, "power sold, not load"  # session 26023 (AES\'s 10-K of 2022, a Known limit)\n'
     '    if re.search(r"(?:\\bgigawatts?|^)\\s*of (?:wind|solar) energy\\b[^.;]{0,40}$", before, re.I):  # the figure before ends the before-text\n'
     '        return False, "a label of generation output, not load"  # session 26023 (Portland\'s wind label)\n'
     '    if re.match(r"\\s*(?:Not included in plan|Visible opportunity beyond the plan)\\b", after, re.I) and \\\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 37: {len(EDITS)} edits")
