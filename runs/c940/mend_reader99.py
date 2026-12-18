"""Mend 99 (session 26023, eye read 50, K28). PPL's 8-K of 7 August 2026: "The potential economic development pipeline in the
Louisville Gas and Electric Company (LG&E) and Kentucky Utilities Company (KU) service territories grew to 13.7 GW ..., of
which 11.6 GW are tied to data center opportunities". Two companies named together own the figure together, so it falls to
the parent (session 26023's rule), and the parent has four states: the row had no state and no grid. The companies joined
by "and" are now kept, and when their EIA-861 states share exactly one, the row takes it ("the companies named together,
their one shared state in EIA-861"); when they have one balancing authority, the grid too. Not when the sentence names a
state. Alliant's "IPL's and WPL's" (Iowa, Wisconsin) share none and keep none."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''    if named:  # session 26023: two of the parent's companies named together own the figure together
        own = [h for h in hits if h[2] == named[0]]
        oth = [h for h in hits if h[2] != named[0]]
        for a1 in own:
            if any(re.fullmatch(r"[^.;\\u2022]{0,40}\\band\\b[^.;\\u2022]{0,40}", a1[3][min(a1[1], b1[1]):max(a1[0], b1[0])])
                   for b1 in oth if a1[1] <= b1[0] or b1[1] <= a1[0]):
                named = None
                break
''',
     '''    joint = []  # session 26023 (mend 99): the companies named together, kept for their shared state
    if named:  # session 26023: two of the parent's companies named together own the figure together
        own = [h for h in hits if h[2] == named[0]]
        oth = [h for h in hits if h[2] != named[0]]
        for a1 in own:
            mt = [b1 for b1 in oth if (a1[1] <= b1[0] or b1[1] <= a1[0])
                  and re.fullmatch(r"[^.;\\u2022]{0,40}\\band\\b[^.;\\u2022]{0,40}", a1[3][min(a1[1], b1[1]):max(a1[0], b1[0])])]
            if mt:
                joint = [named[0]] + sorted({b1[2] for b1 in mt})
                named = None
                break
    jco = [(st, ba) for name, al, st, ba, *_ in ops.get(slug, []) if name in joint]
    jst = set.intersection(*[set(st) for st, ba in jco]) if jco else set()
    jba = {x for st, ba in jco for x in ba}
'''),
    ('''    elif named and len(named[2]) == 1 and (not sts or named[2][0] in sts):  # mend 53: not when the sentence names other states
        state, sb = named[2][0], "the named company's one state in EIA-861"
''',
     '''    elif named and len(named[2]) == 1 and (not sts or named[2][0] in sts):  # mend 53: not when the sentence names other states
        state, sb = named[2][0], "the named company's one state in EIA-861"
    elif not sts and len(joint) >= 2 and len(jst) == 1:  # session 26023 (mend 99): LG&E and KU, both Kentucky's
        state, sb = next(iter(jst)), "the companies named together, their one shared state in EIA-861"
'''),
    ('''    elif named and len(named[3]) == 1 and not aside:
        grid, gb = named[3][0], "the named company's balancing authority in EIA-861"
''',
     '''    elif named and len(named[3]) == 1 and not aside:
        grid, gb = named[3][0], "the named company's balancing authority in EIA-861"
    elif not sts and len(joint) >= 2 and len(jba) == 1 and not aside:  # session 26023 (mend 99)
        grid, gb = next(iter(jba)), "the companies named together, their one balancing authority in EIA-861"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 99 applied")
