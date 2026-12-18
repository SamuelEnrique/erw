"""NOT KEPT (session 26023): it took away right states too: WEC's Vantage figures (Port Washington, WI, named after a bullet
of the slide, 3 and 4 August and 4 September 2026) and NorthWestern's Montana large-load slides (13 February and 25 March
2025) lost their state, 12 rows; FirstEnergy's two WV rows of 28 July 2026 fell into rows of the same figure. The reader
is as table67's. K46 stays in Known limits.

Chain 940 (session 26023), mend 68: eye read 24 K46 (and K6, a Known limit). FirstEnergy's slide of 28 July 2026:
"Contracted data center demand of 6.4 GW ... ■ Substantial Generation opportunities to support increasing data
center demand in West Virginia": the figure, the whole footprint's, took WV from the next bullet. A state named only
after the figure and past the next slide bullet (a square, arrow, round or small square bullet) is not looked for as
the figure's state. Only the state field; the stage and kind words are as before (mends 61 to 63, which cut those at
a bullet, moved other rows and were not kept)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]\n',
     '    nb = re.search("[\\u25a0\\u27a2\\u2022\\u25aa]", s_st[pos + 1:])  # session 26023 (mend 68): not past the next bullet\n'
     '    if nb:\n'
     '        s_st = s_st[:pos + 1 + nb.start()]\n'
     '    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\\b" + nm + r"\\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 68: {len(EDITS)} edits")
