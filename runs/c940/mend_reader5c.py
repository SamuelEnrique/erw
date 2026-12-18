"""Chain 940 (session 26008): the last mends of the fifth round (after mend_reader5.py and mend_reader5b.py), from the
rows the round changed (runs/c940/diff6_7.out, read by eye). Each edit must match once.
    python -I runs/c940/mend_reader5c.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    # "1 GW Google agreement in MPSC approval process" (DTE, 28 July 2026); "the traditional electric operating companies
    # have contracts with new data centers ... covering approximately 16 GW" (Southern, 5 November 2026)
    (r'''                        r"approved (?:\w+ )?(?:agreements?|contracts?)|data cent\w* contracts?"),''',
     r'''                        r"approved (?:\w+ )?(?:agreements?|contracts?)|data cent\w* contracts?|"
                        r"agreements? in (?:\w+ ){0,2}approval process|(?:have|has) contracts? with"),'''),
    # "Following 7 GW of new load agreements signed ..., AEP's incremental load is expected to grow to 63 GW by 2030": a
    # forecast with its own subject does not take the figure before it's stage
    (r'''    if inherit and inherit[0] != "not stated":''',
     r'''    tail = before[cut_b[-1]:] if cut_b else before
    if inherit and inherit[0] != "not stated" and \
            not re.search(r"\b(?:load|demand)\b[^.;]{0,40}\b(?:is|are|will|expected)\b", tail, re.I):  # session 26008'''),
    # "PGE owns 208 MW of the project" (Portland's slides of 17 June 2024, a wind facility)
    (r'''    if re.search(r"NextEra Energy Resources(?:'s?)?\s+(?:\w+\s+){0,4}$", before):  # session 26008''',
     r'''    if re.search(r"\b(?:owns|owned|own)\s*(?:approximately\s+|about\s+|~\s*)?$", before):  # session 26008
        return False, "not load: ownership of a resource"
    if re.search(r"NextEra Energy Resources(?:'s?)?\s+(?:\w+\s+){0,4}$", before):  # session 26008'''),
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
