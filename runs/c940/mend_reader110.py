"""Mend 110 (session 26023, runs/c940/unseen_figures.py after mend 109, C940-166). DTE's deck of 13 February 2025:
"increasing current potential data center load to ~2,100 MW2, will drive ~40% sales growth" sets footnote 2 on the unit,
and the figure was not seen. A unit followed by one footnote digit and a space or a comma is a figure too ("MW2025" is
not). Mend 109's letters are now b or c only: "MWa" is average megawatts (PGE's 10-K, "capped at 119 MWa in total", runs/c940/unseen_sentences.py). With mend 109 this leaves no MW or GW token in the extract unseen but MWh, MWac, MWdc, MW-day and MWe."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''(?:\\b|(?=[abc]\\s))"), re.I)  # mend 109: "~195 MWb signed YTD"''',
     '''(?:\\b|(?=[abc]\\s)|(?=\\d[,;.]?\\s))"), re.I)  # mend 109: "~195 MWb signed YTD"; mend 110: "~2,100 MW2, will"'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 110 applied")

# then, by hand in the same step: "(?=[abc]\\s)" became "(?=[bc]\\s)" in the reader (see the reader's line 36)
