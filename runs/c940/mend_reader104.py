"""Mend 104 (session 26023, the read of the "in service" rows of table103). Oncor's deck of 5 November 2026 sets two
quarters side by side: "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW Studied Load Energized Studied Load Energized Base Load
Base Load 44 GW 45 GW". The Q2 column (17 GW studied, 8 GW energized, 44 GW in all) is the quarter before, the rows of
Oncor's filings of 6 August 2026; it was read as figures of 5 November. Under two quarter headings, in the runs of values
the chart's own labels join (Studied Load, Energized, Base Load), the first half of each run is the earlier quarter's:
"an earlier value the filing compares with (the chart's earlier quarter)"; the second half is the quarter's own and is
taken as load (its stage from the chart's label, as before). One deck in the extract has the layout. The first draft
looked 400 characters on and took the next chart's "Eligible Load Conditional Load 19 GW 14 GW" for a column, and lost
the Q3 21 GW, which had been taken only as continuing the figure before it; the second draft read only the first run."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''            ok, why, words = True, "", ("TSAs of", "before")  # session 26023 (mend 79): "ComEd Announces New TSAs of 6.5+ GW"
''',
     '''            ok, why, words = True, "", ("TSAs of", "before")  # session 26023 (mend 79): "ComEd Announces New TSAs of 6.5+ GW"
        qq = re.search(r"\\bQ[1-4]\\s?-\\s?20\\d\\d\\s+Q[1-4]\\s?-\\s?20\\d\\d\\s+", s[:m.start()])
        if qq:  # session 26023 (mend 104): two quarters side by side; the first half of each run of values is the earlier
            at = qq.end()
            while True:
                run = re.match(r"((?:\\d[\\d.,]*\\s*GW\\s*)+)((?:(?:Studied Load|Energized|Base Load)\\s*)*)", s[at:])
                if not run:
                    break
                vals = [at + v.start() for v in re.finditer(r"\\d[\\d.,]*\\s*GW", run.group(1))]
                if len(vals) >= 2 and len(vals) % 2 == 0 and m.start() in vals:
                    if m.start() in vals[:len(vals) // 2]:
                        ok, why = False, "an earlier value the filing compares with (the chart's earlier quarter)"
                    else:
                        ok, why = True, ""
                at += run.end()
                if not run.group(2):
                    break
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 104 applied")
