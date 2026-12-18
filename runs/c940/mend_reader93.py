"""Mend 93 (session 26023, eye read 46, K49). Alliant's release of 1 May 2026: "Signed an approximately 370 MW electric
service agreement in Iowa, total contracted data center demand is now approximately 3.4 GW". The 3.4 GW is Alliant's total,
Iowa and Wisconsin (QTS Madison's 900 MW among it), but it took IA, the state of the 370 MW named in the same sentence. A
figure that its own words call a total ("total ... is now", "a total of") no longer takes a state named only in a comma
part of the sentence that holds another figure and not this one; it reads "not stated (the state named is another
figure's)"."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    if len(sts) == 1:
        state, sb = sts[0], "named in the sentence"
''',
    '''    tot_other = False  # session 26023 (mend 93): a total takes no state named only beside another figure
    if len(sts) == 1 and re.search(r"\\btotal\\b[^,;.]{0,60}$", s[max(0, pos - 80):pos], re.I):
        nm = next(n for n, c in STATES.items() if c == sts[0])
        parts = [(m.start(), m.end()) for m in re.finditer(r"[^,]+", s)]
        own = next(((a1, b1) for a1, b1 in parts if a1 <= pos < b1), None)
        figs_in = lambda a1, b1: [f.start() for f in re.finditer(r"\\d[\\d.,]*\\s*(?:MW|GW|megawatts?|gigawatts?)\\b", s[a1:b1], re.I)]
        where = [(a1, b1) for a1, b1 in parts if re.search(r"(?<!West )\\b" + nm + r"\\b", s[a1:b1])]
        tot_other = bool(where) and own is not None and all((a1, b1) != own and figs_in(a1, b1) for a1, b1 in where)
    if len(sts) == 1 and tot_other:
        state, sb = "", "not stated (the state named is another figure's)"
    elif len(sts) == 1:
        state, sb = sts[0], "named in the sentence"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 93 applied")
