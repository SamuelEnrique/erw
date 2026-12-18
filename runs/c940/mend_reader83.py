"""Mend 83 (session 26023, the readings new since reread74). Oncor's deck of 26 February 2026: "Active Requests Load
2026 RTP Load Data Center / IT 384 255 GW▪ At least 38 GW of large load currently expected to be included in Oil + Gas
114 4 GW 4 Oncor's 2026 RTP filing". The 38 GW took its kind from "Oil + Gas", the next table row's label. On the
side after a figure, a label followed by its own count and figure ("Oil + Gas 114 4 GW") is another row of a table,
not the figure's kind (the words after a figure end at the next figure, so the row may show only its label and
count): it is set aside before the words after the figure are read for a kind."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        t = re.sub(r"\\bexclud(?:es|ing)\\s+(?:other large[- ]loads?|other load)", " ", t, flags=re.I)  # session 26023 (mend 44)
''',
    '''        t = re.sub(r"\\bexclud(?:es|ing)\\s+(?:other large[- ]loads?|other load)", " ", t, flags=re.I)  # session 26023 (mend 44)
        if side == "after":  # session 26023 (mend 83): "Oil + Gas 114 4 GW" after the figure is the next row of a table
            t = re.sub(r"(?:Data\\s?Cen\\s?ter\\s*/\\s*IT|Oil\\s*(?:\\+|&|and)\\s*Gas|Utility\\s*(?:\\+|&|and)\\s*Government|Manufacturing|Crypto\\w*)"
                       r"\\s+(?!(?:19|20)\\d\\d\\b)\\d{1,4}\\s*(?:\\d[\\d,.]*\\s*(?:GW|MW)s?\\b|$)", " ", t, flags=re.I)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 83 applied")
