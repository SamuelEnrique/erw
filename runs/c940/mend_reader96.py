"""Mend 96 (session 26023, the grid against the state, runs/c940/grid_vs_state.out). A row with a state but no grid, where
the parent has more than one balancing authority and the sentence names none, now takes the one balancing authority of the
parent's operating companies in that state, when they have exactly one in EIA-861: NorthWestern Energy LLC's NWMT for its
Montana rows, Cheyenne Light's and Black Hills Power's WACM for Wyoming, LG&E's and KU's LGEE for Kentucky. Not when the
grid basis is anything but "not stated" (several ISOs named), not for another body's figure (the merged NextEra and
Dominion pipeline), and not when the companies in the state
have several (Montana-Dakota Utilities: MISO, SWPP and WACM)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]
''',
    '''        if state and not grid and gb == "not stated" and not at_other and not whose.startswith("another body's"):  # mend 96
            sba = sorted({x for name, al, st, ba, *_ in ops.get(slug, []) if state in st for x in ba})
            if len(sba) == 1:
                grid, gb = sba[0], "the parent's companies in the state, their one balancing authority in EIA-861"
        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 96 applied")
