"""Chain 940 (session 26009): after runs/c940/mend_reader6.py. Chain 925's tests keep a filing's pipeline total as a row
of its stage when its parts are rows too (PPL's 35.3 GW, test_session24105); so the total is kept and its measure words
say it holds the parts. "System Peak ~20GW Uncommitted Load Opportunity" (Pinnacle, test_session24105) is not a system
peak: the peak of a system needs a joining word ("of", "at", "is"). Each edit must match once.
    python -I runs/c940/mend_reader6b.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    (r'''            judged[i] = (False, "a total of stages (the filing's), its parts given beside it", judged[i][2])''',
     r'''            judged[i] = (True, "", ("(a total; the parts given beside it are rows of their own) " + judged[i][2][0], judged[i][2][1]))'''),
    (r'''PEAK2 = re.compile(r"\b(?:system|record|all-time) peak(?: (?:load|demand))?\s*(?:(?:is|was)\s+)?(?:of|at|to|reached)?\s*"''',
     r'''PEAK2 = re.compile(r"\b(?:system|record|all-time) peak(?: (?:load|demand))?\s*(?:(?:is|was)|(?:(?:is|was)\s+)?(?:of|at|to|reached))\s*"'''),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit not applied: {n} matches for {old[:80]!r}")
    s = s.replace(old, new)
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS)} edits applied")
