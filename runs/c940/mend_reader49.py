"""Chain 940 (session 26023): mend 49 of runs/c925/large_load_rows.py, from Part F's figures after mend 45. Dominion's
slides of 18 May 2026 (the merger with NextEra): "FPL: Internal forecast, includes 8 GW of large load at FPL through
2032". The figure is said to be at another parent's operating company (FPL, NextEra's); the reader named it to
Dominion's own nearest company (Dominion Energy South Carolina) and, after mend 45, marked it the company's own. When
the words just after a figure say it is "at" an operating company of another parent and of none of the filer's, the
row is marked another company's, naming it; its utility is the filer's parent, not one of its companies, and its state
and grid are the named company's (its one state and balancing authority in EIA-861).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader49.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            x_whose=whose_of(s, a, b),\n',
     '            x_whose=at_other or whose_of(s, a, b),\n'),
    ('        utility, ub, state, sb, grid, gb = place(s, ctx, a, slug, ops, ul)\n',
     '        utility, ub, state, sb, grid, gb = place(s, ctx, a, slug, ops, ul)\n'
     '        at_other = ""  # session 26023 (mend 49): "8 GW of large load at FPL" in Dominion\'s slides\n'
     '        mo = re.match(r"\\s*(?:[\\w-]+\\s+){0,5}?at ([A-Z][\\w&.-]+(?: [A-Z][\\w&.-]+){0,3})", s[b:b + 80])\n'
     '        if mo:\n'
     '            own = {w for name, al, *_ in ops.get(slug, []) for w in [name] + al}\n'
     '            other = [(name, sl, st, ba) for sl, lst in ops.items() if sl != slug for name, al, st, ba, *_ in lst for w in [name] + al\n'
     '                     if len(w) >= 3 and re.match(re.escape(w) + r"(?![\\w&])", mo.group(1))]\n'
     '            if other and not any(re.match(re.escape(w) + r"(?![\\w&])", mo.group(1)) for w in own if len(w) >= 3):\n'
     '                at_other = "another company\'s, by the words after it: at " + other[0][0]\n'
     '                utility, ub = ul.get(slug, {}).get("parent", slug), "the parent (the figure is at another parent\'s company)"\n'
     '                ost, oba = other[0][2], other[0][3]\n'
     '                state, sb = (ost[0], "the company the figure is at, its one state in EIA-861") if len(ost) == 1 else ("", "not stated")\n'
     '                grid, gb = (oba[0], "the company the figure is at, its balancing authority in EIA-861") if len(oba) == 1 else ("", "not stated")\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 49: {len(EDITS)} edits")
