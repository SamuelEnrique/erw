"""NOT KEPT (session 26023): alone it added FirstEnergy's ~6 GW with the next bullet's stage (under agreement, from
"Signed reservation agreement" for turbines), and mends 62 and 63, which mended that stage, each moved other rows
wrongly (runs/c940/diff_61_62.read.out, diff_61_63.read.out). The reader was restored to after mend 60; the drop is in
Known limits (review C940-90).

Chain 940 (session 26023), mend 61: is_load's words after a figure stop at a slide's bullet mark. FirstEnergy's slide
of 27 October 2026: "WV Pipeline demand increased ~6x to ~6 GW \u25a0 Expect order for WV Maidsville CCGT facility in 4Q26":
the six words after the figure ran into the next bullet, found "CCGT" and dropped the figure as not load. Found by eye
read 21 (the figures not taken, N2; review C940-90)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    lead = " ".join(re.findall(r"[A-Za-z&\'-]+", after)[:6])\n'
     '    nl, ld = NOT_LOAD.search(lead), LOAD.search(lead)\n',
     '    lead = " ".join(re.findall(r"[A-Za-z&\'-]+", re.split("[\\u25a0\\u27a2\\u2022\\u25aa\\u25e6\\u25cf\\u2023]", after)[0])[:6])  # session 26023 (mend 61): not past a bullet\n'
     '    nl, ld = NOT_LOAD.search(lead), LOAD.search(lead)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 61: {len(EDITS)} edits")
