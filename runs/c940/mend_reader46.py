"""Chain 940 (session 26023): mend 46 of runs/c925/large_load_rows.py, from Part F's new figures after mend 45. The
grid read an ISO named anywhere in the sentence (on a slide, the slide) before the named company's own balancing
authority: FPL's "8 GW of large load at FPL through 2032" (NextEra's and Dominion's slides of 18 May 2026) read PJM
from the next clause, "Dominion Energy VA/NC: PJM Load forecast". An ISO named only outside the figure's own clause
(mend 45's clause) now gives way to the named company's one balancing authority in EIA-861; an ISO in the clause, or
no named company, reads as before.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader46.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if len(isos) == 1:\n'
     '        grid, gb = isos[0], "named in the sentence"\n',
     '    if len(isos) == 1 and named and len(named[3]) == 1 and named[3][0] != isos[0] and not re.search(dict(ISO)[isos[0]], clause_of(s, pos, pos + 1)):\n'
     '        grid, gb = named[3][0], "the named company\'s balancing authority in EIA-861 (the ISO is named in another clause)"  # session 26023 (mend 46)\n'
     '    elif len(isos) == 1:\n'
     '        grid, gb = isos[0], "named in the sentence"\n'),
    ('def whose_of(s, a, b):\n'
     '    """Session 26023 (mend 45): another body\'s words count only within the figure\'s own clause."""\n',
     'def clause_of(s, a, b):\n'
     '    """Session 26023 (mend 46): the figure\'s own clause, as whose_of reads it."""\n'
     '    ends = [m.end() for m in CLAUSE_END.finditer(s, max(0, a - 600), a)]\n'
     '    lo = max([a - 200, 0] + ends[-1:])\n'
     '    while ends and ends[-1] == lo and re.match(r"\\s*Includ(?:es|ing)\\b", s[lo:a]):\n'
     '        ends.pop()\n'
     '        lo = max([a - 600, 0] + ends[-1:])\n'
     '    m = CLAUSE_END.search(s, b, min(len(s), b + 200))\n'
     '    return s[lo:m.start() if m else min(len(s), b + 200)]\n'
     '\n'
     '\n'
     'def whose_of(s, a, b):\n'
     '    """Session 26023 (mend 45): another body\'s words count only within the figure\'s own clause."""\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 46: {len(EDITS)} edits")
