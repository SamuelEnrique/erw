"""Chain 940 (session 26023): mend 17 of runs/c925/large_load_rows.py, from eye read 8 of table16 (runs/c940/eye8/).
Two faults, each narrow:
- K45, FirstEnergy's slides of 27 October 2026: "Contracted data center demand nearly doubled at ~8 GW > Pipeline demand
  at 19 GW": the stage words after the figure lie past a bullet symbol, in the next bullet, while the figure's own
  bullet names its stage before it. The figure's own bullet wins.
- K9, NiSource's 10-Q of 29 October 2025: "a one-time option ... to halve the committed capacity under the Data Center
  Contract to 1,200 MW": the halved figure is an option's, not load under the contract.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader17.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        h = a if (a and (not b or a[0] <= b[0])) else b\n        return h[1], h[2], "the sentence"\n',
     '        h = a if (a and (not b or a[0] <= b[0])) else b\n'
     '        if a and b and h is a and BULLET_SYM.search(after[:a[0]]) and not BULLET_SYM.search(before[len(before) - b[0]:]):\n'
     '            h = b  # session 26023 (eye8 K45): the stage of the figure\'s own bullet, not the next bullet\'s\n'
     '        return h[1], h[2], "the sentence"\n'),
    ('    if re.search(r"\\bacquisition of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):  # session 26020 (eye6 K39)',
     '    if re.search(r"\\boption\\b[^.;]{0,80}\\b(?:halve|reduce|lower)\\b[^.;]{0,80}\\bto\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "not load: an option to reduce a contract\'s capacity"  # session 26023 (eye8 K9, NiSource)\n'
     '    if re.search(r"\\bacquisition of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):  # session 26020 (eye6 K39)'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 17: {len(EDITS)} edits")
