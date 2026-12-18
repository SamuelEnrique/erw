"""Chain 940 (session 26023): mend 45 of runs/c925/large_load_rows.py, from the "whose" field read whole for the rows
marked another body's (14 rows, runs/c940/whose_other_read.out). The field read another body's words anywhere in the
sentence; on a slide the sentence is the slide, so Oncor's own "15 GW 25 GW interconnection" (slides of 6 August 2024)
read as ERCOT's from "ERCOT forecasts 152 GW of peak load" a bullet later, and FPL's "8 GW of large load at FPL
through 2032" (an internal forecast) read as PJM's from the next clause, "Dominion Energy VA/NC: PJM Load forecast".
Another body's words now count only within the figure's own clause: from the last ";", sentence end or bullet before
the figure to the first after it, at most 200 characters on each side; a clause that begins "Includes" is read with
the clause above it (Oncor's "ERCOT forecasts 152 GW of peak load by 2030 ... Includes 24 GW demand in the Permian
Basin" stays ERCOT's).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader45.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            x_whose=("another body\'s, by the sentence: " + OTHER.search(s).group(0)[:60]) if OTHER.search(s) else "the company\'s",\n',
     '            x_whose=whose_of(s, a, b),\n'),
    ('YEARF = re.compile(r"\\b((?:20)\\d\\d)F\\b")\n',
     'YEARF = re.compile(r"\\b((?:20)\\d\\d)F\\b")\n'
     'CLAUSE_END = re.compile("[;\\u25a0\\u27a2\\u2022\\u25aa\\u25e6\\u25cf\\u2023]|\\\\.(?=\\\\s+[A-Z])")\n'
     '\n'
     '\n'
     'def whose_of(s, a, b):\n'
     '    """Session 26023 (mend 45): another body\'s words count only within the figure\'s own clause."""\n'
     '    ends = [m.end() for m in CLAUSE_END.finditer(s, max(0, a - 600), a)]\n'
     '    lo = max([a - 200, 0] + ends[-1:])\n'
     '    while ends and ends[-1] == lo and re.match(r"\\s*Includ(?:es|ing)\\b", s[lo:a]):\n'
     '        ends.pop()  # a sub-item ("Includes 24 GW demand in the Permian Basin") is read with the clause above it\n'
     '        lo = max([a - 600, 0] + ends[-1:])\n'
     '    m = CLAUSE_END.search(s, b, min(len(s), b + 200))\n'
     '    hi = m.start() if m else min(len(s), b + 200)\n'
     '    o = OTHER.search(s[lo:hi])\n'
     '    return ("another body\'s, by the sentence: " + o.group(0)[:60]) if o else "the company\'s"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 45: {len(EDITS)} edits")
