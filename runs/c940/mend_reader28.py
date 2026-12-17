"""Chain 940 (session 26023): mend 28 of runs/c925/large_load_rows.py, from reading every "in study" row of table27
(runs/c940/stage_read_in_study.csv: 44 rows, 38 right). One narrow rule:
- "approximately 14 gigawatts are expected to be eligible as base load or studied load" (CenterPoint, S1): "studied" in
  "base load or studied load" names a class a figure may fall in, not a study the figure is in.
  The same words in an endnote ("not expected to be eligible for base load or studied load") had given "12 GWs of
  Batch Zero demand" (S3) the stage in study; it now takes "eligible", as the slide's other Batch Zero figures do.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader28.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        return True  # session 26023 (T53): "Study Load: 75 MW" labels a size (NorthWestern)\n',
     '        return True  # session 26023 (T53): "Study Load: 75 MW" labels a size (NorthWestern)\n'
     '    if re.fullmatch(r"stud(?:y|ies|ied)", mm.group(0), re.I) and re.search(r"\\bbase(?: load)? or\\s+$", pre, re.I):\n'
     '        return True  # session 26023 (stage_read S1): "eligible as base load or studied load" is a class, not a study\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 28: {len(EDITS)} edits")
