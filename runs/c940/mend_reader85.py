"""Mend 85 (session 26023, rows with no state whose sentence names one state: runs/c940/nostate_onestate.out S11 to
S13). MDU's releases of 8 August and 7 November 2024: "the utility filed with the North Dakota Public Service
Commission an electric service agreement request to serve an additional 225 MW data center load", and "a request with
the South Dakota Public Utilities Commission ... to a data center to be located near Leola, SD". The 10-Q's "NDPSC" and
"near Leola, South Dakota" give ND and SD; the commission's full name and the place with its postal code gave none,
because a state followed by "Public" is read as part of a name and COMMISSION holds abbreviations only.
(1) A state commission named in full ("North Dakota Public Service Commission", "Public Utilities Commission",
"Corporation Commission", "Board of Public Utilities") counts as a commission named.
(2) When no state and no commission is named, a place written with its postal code after "in", "near" or "at"
("near Leola, SD") gives the state."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    cms = sorted({st for c, st in COMMISSION.items() if re.search(r"\\b" + c + r"\\b", s)})
''',
    '''    cms = sorted({st for c, st in COMMISSION.items() if re.search(r"\\b" + c + r"\\b", s)})
    cms = sorted(set(cms) | {code for nm, code in STATES.items() if re.search(  # session 26023 (mend 85): the full name
        r"(?<!West )\\b" + nm + r"\\s+(?:Public\\s+(?:Service|Utilit(?:y|ies))\\s+Commission|Utilities\\s+Commission|Corporation\\s+Commission|Board\\s+of\\s+Public\\s+Utilities)\\b", s)})
    pcs = sorted({m.group(1) for m in re.finditer(r"\\b(?:in|near|at)\\s+[A-Z][a-z]+(?:\\s[A-Z][a-z]+)?,\\s([A-Z]{2})\\b", s)
                  if m.group(1) in set(STATES.values())})  # session 26023 (mend 85): "near Leola, SD"
'''),
    (
    '''    elif not sts and len(cms) == 1:
        state, sb = cms[0], "the state commission the sentence names"
''',
    '''    elif not sts and len(cms) == 1:
        state, sb = cms[0], "the state commission the sentence names"
    elif not sts and not cms and len(pcs) == 1:
        state, sb = pcs[0], "the place the sentence names, with its state"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 85 applied")
