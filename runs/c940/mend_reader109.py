"""Mend 109 (session 26023, the read of every CMS row, C940-165). CMS's slide of 27 October 2026 sets a footnote letter
right on the unit: "~100 MWb signed in 2025 450 MW Onlineb ~195 MWb signed YTD". The figure pattern wants a word end
after the unit, so "~100 MWb" and "~195 MWb" were not figures at all (neither taken nor dropped). The reader now
takes a unit followed by one footnote letter (a, b or c) and a space as a figure; "MWh" and "MWac" stay as they were.
In the whole extract only these two figures have such a letter."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''FIG = textutil.FIG
''',
     '''FIG = re.compile(textutil.FIG.pattern.replace(r"(MWs?|GWs?|megawatts?|gigawatts?)\\b", r"(MWs?|GWs?|megawatts?|gigawatts?)(?:\\b|(?=[abc]\\s))"), re.I)  # mend 109: "~195 MWb signed YTD"
assert FIG.pattern != textutil.FIG.pattern
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 109 applied")
