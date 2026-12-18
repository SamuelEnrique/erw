"""NOT KEPT. Mend 75 (session 26023, eye read 37 K17): the words after a figure that tell its kind of load stop at the next
bullet when the figure's own bullet names large load before it. FirstEnergy's "22 large load studies >500MW in 2024 estimated at +17,500MW • Projected data center growth
through 2033" read as data centers from the next bullet. The state is not touched (mend 68, not kept).
First draft (cut at every next bullet): 19 rows, 12 of them data centers (the Vantage site, DTE's Google 1 GW) losing
that kind. Second draft (only where the own bullet names large load): 0 rows, as the words before a figure stop at the
figure before it (">500MW"). Not kept; the reader is as after mend 74; a Known limits line."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    for side, t in (("after", after[:100]), ("before", before[-100:])):
''',
    '''    aft = after[:100]
    if re.search(r"\\blarge[- ]loads?\\b", BULLET_SYM.split(before)[-1], re.I):  # session 26023 (mend 75): the figure's own bullet
        aft = BULLET_SYM.split(aft)[0]  # names large load: the next bullet's words are not its kind
    for side, t in (("after", aft), ("before", before[-100:])):
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 75 applied")
