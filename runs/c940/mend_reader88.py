"""Mend 88 (session 26023, the consistency read of table87). Black Hills names its Wyoming utility, Cheyenne Light Fuel &
Power in EIA-861, "Wyoming Electric" ("Wyoming Electric entered into a generation reservation agreement with a
prospective new customer seeking to construct a 1.8 GW data center"), and its South Dakota utility, Black Hills Power,
"South Dakota Electric". The reader knew neither name, so the 1.8 GW read in three filings of 2026 had no company and no
state, while the same figure in a sentence naming "Wyoming" had WY. Both names are now aliases of their EIA-861
operating companies, written by hand like the others. With them, Black Hills's company-wide "data center pipeline to 3 GW+"
(4 February 2026) took Wyoming Electric from "Served four new peaks at Wyoming Electric" 220 characters later in a slide
naming six states; in a sentence naming several states, a company named only more than 150 characters after the figure
no longer owns it."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''"3461": ["Cheyenne Light"], "19545": ["Black Hills Power"],''',
    '''"3461": ["Cheyenne Light", "Wyoming Electric"], "19545": ["Black Hills Power", "South Dakota Electric"],  # mend 88: Black Hills's names'''),
    (
    '''                        best = (d, (name, w, st, ba), txt[max(0, p - 150):p])
''',
    '''                        best = (d, (name, w, st, ba), txt[max(0, p - 150):p])
                        far = where == "s" and mm.start() - p > 150  # mend 88: named only well after the figure
'''),
    (
    '''    named = best[1] if best else None
''',
    '''    named = best[1] if best else None
    if named and far and len({c for nm, c in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b", s)}) >= 2:
        named = None  # mend 88: a sentence of several states; a company named only far after the figure is not its owner
'''),
    (
    '''    best = None
    hits = []''',
    '''    best, far = None, False
    hits = []'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 88 applied")
