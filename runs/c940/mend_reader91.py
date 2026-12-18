"""Mend 91 (session 26023, the read of rows with no service date whose figure a year follows). Two dates the reader
missed. FirstEnergy's FactBook of 28 April 2026 writes the forecast year before the measure: "2035F Contracted demand of
4.3 GW" and "2035F Pipeline demand of 14.9 GW"; a year with F (forecast) right before "<one or two words> demand of" now
dates the figure, as "growth through 2033 of" does (mend 70). PPL's 10-K of 28 February 2025: "load growth increases by
2,000 megawatts between now and 2032"; "between now and" a year right after the figure now dates it."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        if not date_words:  # session 26023 (mend 70): "growth through 2033 of +4,000MW"
''',
    '''        if not date_words:  # session 26023 (mend 91): "2035F Contracted demand of 4.3 GW"; "between now and 2032"
            fy = re.search(r"\\b(((?:19|20)\\d\\d)F)\\s+(?:[A-Za-z-]+\\s+){0,2}demand\\s+of\\s*[+~]?\\s*$", before[-60:])
            bn = re.match(r"\\s*(?:megawatts|MWs?|GWs?|gigawatts)?\\s*(between now and\\s+((?:19|20)\\d\\d))\\b", after)
            if fy:
                date_words, year = fy.group(1), fy.group(2)
            elif bn:
                date_words, year = bn.group(1), bn.group(2)
        if not date_words:  # session 26023 (mend 70): "growth through 2033 of +4,000MW"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 91 applied")
