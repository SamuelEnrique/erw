"""Chain 940 (session 26023): mend 47 of runs/c925/large_load_rows.py, mend 46's rule for the state. A state named in
the sentence (on a slide, the slide) but only outside the figure's own clause now gives way to the named company's one
state in EIA-861; a state in the figure's clause, or no named company with one state, reads as before.
NOT KEPT: tried at 12:11 UTC on table46, it changed no row (runs/c940/diff_46_47.out); the reader was restored from
runs/c940/large_load_rows.before47.py. Kept here as a record only.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader47.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if len(sts) == 1:\n'
     '        state, sb = sts[0], "named in the sentence"\n'
     '    elif not sts and len(cms) == 1:\n',
     '    if len(sts) == 1 and named and len(named[2]) == 1 and named[2][0] != sts[0] and \\\n'
     '            not any(re.search(r"\\b" + nm + r"\\b", clause_of(s_st, pos, pos + 1)) for nm, c in STATES.items() if c == sts[0]):\n'
     '        state, sb = named[2][0], "the named company\'s one state in EIA-861 (the state is named in another clause)"  # session 26023 (mend 47)\n'
     '    elif len(sts) == 1:\n'
     '        state, sb = sts[0], "named in the sentence"\n'
     '    elif not sts and len(cms) == 1:\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 47: {len(EDITS)} edits")
