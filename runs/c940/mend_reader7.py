"""Chain 940 (session 26010): the seventh and last round of Part A's mends to runs/c925/large_load_rows.py, from the
fifth eye read (runs/c940/eye5/, seed 9405, drawn from runs/c940/table9 after the sixth round; its share is the one
reported). Each edit must match once.
    python -I runs/c940/mend_reader7.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    # "customers with demand requirements of 100 MW or greater" (eye5 K17), "Large load customers, each seeking 100
    # megawatts or more" (K37), "the one megawatt exception" (K40); "Projecting total data center load exceeding one
    # gigawatt" is load (D55)
    (r'''    if (THRESH_AFTER.match(after) and THRESH_NOUN.search(before)) or THRESH_BEFORE.search(before) or ''',
     r'''    projected = re.search(r"\b(?:total|projecting|projected|expect\w*|forecast\w*)\b[^.;]{0,50}\bexceeding\s*$", before, re.I)
    if (THRESH_AFTER.match(after) and re.search(r"(?:customers?|loads?|users?|facilit\w+|projects?|requests?)\b[^.;\d]{0,45}$", before, re.I)) \
            or re.match(r"\s*exception\b", after, re.I):  # session 26010
        return False, "a threshold, not load"
    if (THRESH_AFTER.match(after) and THRESH_NOUN.search(before)) or (THRESH_BEFORE.search(before) and not projected) or '''),
    # "an additional 50 MW expected to be fully online by the end of the second quarter of 2026" (eye5 K12)
    (r'''FUTURE = re.compile(r"\b(?:expected to|scheduled to|planned to|plans? to|will|to be|anticipated to|intends? to)\s+(?:\w+\s+)?(?:be\s+)?$", re.I)''',
     r'''FUTURE = re.compile(r"\b(?:expected to|scheduled to|planned to|plans? to|will|to be|anticipated to|intends? to)\s+(?:\w+\s+){0,2}?(?:be\s+)?(?:\w+\s+)?$", re.I)'''),
    # "supported by up to ~1 GW of existing capacity" (eye5 K49)
    (r'''                      r"NextEra Energy Resources|new projects placed (?:into|in) service|\bownership\b", re.I)''',
     r'''                      r"NextEra Energy Resources|new projects placed (?:into|in) service|\bownership\b|existing capacity", re.I)'''),
    # "NIPSCO entered into an agreement with Microsoft, which will be submitted to the IURC for approval" (eye5 K41)
    (r'''                        r"under agreement|reached an agreement|''',
     r'''                        r"under agreement|reached an agreement|entered into (?:an? |the )?(?:[\w-]+ ){0,2}agreements? with|'''),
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
