"""Mend 78 (session 26023, the "no load word" figures of sentences that gave rows: S22). A figure with no load word of
its own, followed in the same clause by a figure "of additional load" (or demand), is load: "additional" says the first
is load too. FirstEnergy's 10-Q of 28 October 2026: "FirstEnergy has contracted approximately 8 GWs of capacity and was
in active negotiations concerning approximately 4 GWs of additional load." The 4 GW was a row; the contracted 8 GW was
left out as "no load word beside the figure"."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    for _ in range(2):  # session 26007: a figure beside a peak in the same slide row is a peak too, both ways
''',
    '''    for i in reversed(range(len(figs) - 1)):  # session 26023 (mend 78): "8 GWs of capacity and ... 4 GWs of additional load"
        if judged[i][0] or judged[i][1] != "no load word beside the figure" or not judged[i + 1][0]:
            continue
        gap = s[figs[i].end():figs[i + 1].start()]
        if re.search(r"[.;:\\u2022]", gap) or len(gap) > 120 or NOT_LOAD.search(gap):
            continue
        if re.match(r"\\s*(?:\\(\\s*(?:MW|GW)s?\\s*\\)\\s*)?of\\s+additional\\s+(?:new\\s+)?(?:large[- ])?(?:load|demand)\\b", s[figs[i + 1].end():], re.I):
            judged[i] = (True, "", ("(the next figure's \\"additional load\\" names it load) " + judged[i][2][0], judged[i][2][1]))
    for _ in range(2):  # session 26007: a figure beside a peak in the same slide row is a peak too, both ways
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 78 applied")
