"""NOT KEPT (session 26023): it mended FirstEnergy's ~6 GW and 19 GW, but moved Sempra's 27 GW of 6 August 2026 from
"Eligible" (asked) to "studies" (in study), a word of another line of the same checklist slide, and added a second
44 GW row (runs/c940/diff_61_63.read.out). Restored with mend 61 to after mend 60.

Chain 940 (session 26023), mend 63: the first part of mend 62 alone. In stage_of, a bullet mark between the figure
before and this one cuts the words before it as a separator does, so the figure's own bullet's stage words count.
FirstEnergy's slide of 27 October 2026: "... in active contract negotiations with ~4 GW \u27a2 WV Pipeline demand
increased ~6x to ~6 GW" gave the ~6 GW the next bullet's "Signed reservation agreement" (review C940-90)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    cut_b = [mm.end() for mm in SEP.finditer(before)] if prev_fig else []\n',
     '    cut_b = [mm.end() for mm in SEP.finditer(before)] if prev_fig else []\n'
     '    if prev_fig:  # session 26023 (mend 63): a bullet mark between the figures cuts as a separator does\n'
     '        cut_b = sorted(cut_b + [mm.end() for mm in BULLET_SYM.finditer(before)])\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 63: {len(EDITS)} edits")
