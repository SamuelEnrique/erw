"""Mend 82 (session 26023, eye read 42 K29). "Three 115/13kV substations accommodating 100 MWs of new and existing
customer load" (Exelon's slides of 1 August 2024, Baltimore Peninsula) is what substations can carry, new and existing
load together, not a large load: the same reason as "transmission upgrades to enable approximately 4 gigawatts".
The figure was a row (not stated)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        return False, "what transmission can carry, not load"  # session 26023 (inherit_read I47, I49; eye8 K33)
''',
    '''        return False, "what transmission can carry, not load"  # session 26023 (inherit_read I47, I49; eye8 K33)
    if re.search(r"\\bsubstations?\\b[^.;]{0,60}?\\b(?:accommodating|to accommodate)\\s+(?:approximately\\s+|about\\s+|up to\\s+|~\\s*)?$", before, re.I):
        return False, "what transmission can carry, not load"  # session 26023 (mend 82, eye42 K29)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 82 applied")
