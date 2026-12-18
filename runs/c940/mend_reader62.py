"""NOT KEPT (session 26023): both parts together moved 15 rows and added 3; DTE's executed 1.4 GW became asked,
FirstEnergy's "expect 1.5 GW to be contracted" became under agreement, Sempra's 27 GW took "studies" from another
bullet (runs/c940/diff_61_62.read.out). The reader was restored to after mend 61; mend 63 tries the first part alone.

Chain 940 (session 26023), mend 62: stage_of keeps a figure's stage inside its own bullet. FirstEnergy's slide of
27 October 2026: "... in active contract negotiations with ~4 GW \u27a2 WV Pipeline demand increased ~6x to ~6 GW \u25a0
Expect order for WV Maidsville CCGT facility in 4Q26 \u27a2 Signed reservation agreement for turbines". The figure's own
"Pipeline" was set aside (the figure before it shares the segment, no separator between) and the next bullet's
"Signed reservation agreement" gave under agreement. A bullet mark before the figure now cuts the segment as a
separator does, and stage words after the figure count only before the next bullet mark. Found with mend 61 (review
C940-90)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    cut_b = [mm.end() for mm in SEP.finditer(before)] if prev_fig else []\n',
     '    cut_b = [mm.end() for mm in SEP.finditer(before)] if prev_fig else []\n'
     '    if prev_fig:  # session 26023 (mend 62): a bullet mark between the figures cuts as a separator does\n'
     '        cut_b = sorted(cut_b + [mm.end() for mm in BULLET_SYM.finditer(before)])\n'
     '    nb_after = BULLET_SYM.search(after)  # session 26023 (mend 62): stage words after the figure, inside its own bullet only\n'),
    ('           and not (cut_a and mm.start() >= cut_a[-1])]\n',
     '           and not (cut_a and mm.start() >= cut_a[-1]) and not (nb_after and mm.start() >= nb_after.start())]\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 62: {len(EDITS)} edits")
