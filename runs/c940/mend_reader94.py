"""Mend 94 (session 26023, eye read 46, K41). NorthWestern's slides since June 2025 put the data-center items under a heading,
"Large-Load Customers Montana Large-Load Opportunities ✓ Announced: ... ▪ Company: Atlas Power ▪ Load: 75 MW", on a slide
whose text also names South Dakota (its own section, "✓ South Dakota ▪ Significant indications of interest"). Two states
named, so the items had no state, while the same items on the slides of February and March 2025 (Montana only) had MT.
When a row has no state, a heading naming one state's large-load list before the figure ("Montana Large-Load
Opportunities", "<State> Large Load Customers") now gives it: "the list's heading names the state"."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    aside = bool(sts) and ((named and len(named[2]) == 1''',
    '''    if not state:  # session 26023 (mend 94): "Montana Large-Load Opportunities" heads the list the figure is in
        hd = list(re.finditer(r"(?<!West )\\b(" + "|".join(STATES) + r")\\s+Large[- ]Load\\s+(?:Opportunities|Customers)\\b", s[:pos]))
        if hd:
            state, sb = STATES[hd[-1].group(1)], "the list's heading names the state"
    aside = bool(sts) and ((named and len(named[2]) == 1'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 94 applied")
