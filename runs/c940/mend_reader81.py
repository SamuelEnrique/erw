"""Mend 81 (session 26023, the thresholds of sentences that gave rows: S1). "Additional load requests of 2.5 GW+" is a
quantity being negotiated, not a size threshold, and load whatever the next bullet's words are: "additional" before "requests of" says how much, not how large each.
Black Hills's deck of 5 November 2025: "Negotiating with high-quality partners to serve additional load requests of
2.5 GW+"; the figure was left out as "a threshold, not load". Delaware's "large load customers (30+ GW)" in Exelon's
decks stays a threshold."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''            or (re.match(r"\\s*\\+", after) and re.search(r"(?:requests?|stud(?:y|ies)|customers?|loads?) of\\s*$", before, re.I)):
''',
    '''            or (re.match(r"\\s*\\+", after) and re.search(r"(?:requests?|stud(?:y|ies)|customers?|loads?) of\\s*$", before, re.I)
                and not re.search(r"\\badditional\\s+(?:large[- ])?(?:load\\s+)?requests?\\s+of\\s*$", before, re.I)):  # mend 81
'''),
    (
    '''        # session 26007: "future extra-large projects of over 25 MW." (APS, eye2 K30)
        return False, "a threshold, not load"
''',
    '''        # session 26007: "future extra-large projects of over 25 MW." (APS, eye2 K30)
        return False, "a threshold, not load"
    if re.search(r"\\badditional\\s+(?:large[- ])?load\\s+requests?\\s+of\\s*(?:approximately\\s+|about\\s+|over\\s+|~\\s*)?$", before, re.I):
        return True, ""  # session 26023 (mend 81): "additional load requests of 2.5 GW+", not the next bullet's "Generation"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 81 applied")
