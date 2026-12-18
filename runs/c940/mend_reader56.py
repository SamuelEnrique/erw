"""Chain 940 (session 26023): mend 56 of runs/c925/large_load_rows.py, from the rows marked another body's read again
on table53 (runs/c940/whose_read53.out). NextEra's merger releases of 18 May 2026: "more than 130 GW of large-load
opportunities in its pipeline, the combined company will have ..." and "the 130+ GW data center opportunity NextEra
Energy + Dominion Energy" are marked another body's (the combined company's), yet took FL and FPL from NextEra's or
FPL's EIA-861 record. When a figure is another body's, a state or grid that came only from a company's EIA-861 record
is not given; a state or ISO the sentence names still stands.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader56.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]\n',
     '        whose = at_other or whose_of(s, a, b)\n'
     '        if whose.startswith("another body\'s"):  # session 26023 (mend 56): the combined company\'s 130 GW is not FPL\'s\n'
     '            if "EIA-861" in sb:\n'
     '                state, sb = "", "not stated (another body\'s figure)"\n'
     '            if "EIA-861" in gb:\n'
     '                grid, gb = "", "not stated (another body\'s figure)"\n'
     '        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]\n'),
    ('            x_whose=at_other or whose_of(s, a, b),\n',
     '            x_whose=whose,\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 56: {len(EDITS)} edits")
