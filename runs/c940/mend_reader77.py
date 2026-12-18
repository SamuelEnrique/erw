"""Mend 77 (session 26023, eye read 40 N11): a list after "Includes:" whose last item is load is load in every item.
Oncor's 8-K of 6 August 2026: "Includes: ~8 GW already energized and continuing to ramp, ~9 GW with technical studies
validated by ERCOT, and ~10 GW with technical studies awaiting ERCOT validation that will become studied load if not
validated." Only the last item names load; the 9 GW was left out as "no load word beside the figure"."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    for _ in range(2):  # session 26007: a figure beside a peak in the same slide row is a peak too, both ways
''',
    '''    LIST_SEP = r"[^.;:\\u2022]{0,80}?,\\s*(?:and\\s+)?(?:approximately\\s+|about\\s+|nearly\\s+|~\\s*)?"
    for i in reversed(range(len(figs) - 1)):  # session 26023 (mend 77): "Includes: ~8 GW ..., ~9 GW ..., and ~10 GW ... load"
        if judged[i][0] or judged[i][1] != "no load word beside the figure" or not judged[i + 1][0] or \\
                not re.fullmatch(LIST_SEP, s[figs[i].end():figs[i + 1].start()], re.I):
            continue
        j = i
        while j > 0 and re.fullmatch(LIST_SEP, s[figs[j - 1].end():figs[j].start()], re.I):
            j -= 1
        if re.search(r"\\bIncludes?:\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", s[:figs[j].start()], re.I):
            judged[i] = (True, "", ("(an item of a list whose last item is load) " + judged[i][2][0], judged[i][2][1]))
    for _ in range(2):  # session 26007: a figure beside a peak in the same slide row is a peak too, both ways
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 77 applied")
