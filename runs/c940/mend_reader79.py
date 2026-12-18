"""Mend 79 (session 26023, the "no load word" figures of sentences that gave rows: S20). A figure right after "TSAs of"
(transmission security agreements, which large-load customers sign) is load, whatever the next headline's words are.
Exelon's decks of 12 February, 6 May and 30 July 2026 list "January 6, 2026 IL: ComEd Announces New TSAs of 6.5+ GW";
the figure was left out as "not load: Solar" (the next headline, "Prologis Community Solar Launch") or as no load word."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        if re.fullmatch(r"1\\s*(?:GW|MW)", m.group(0)) and re.search(r"\\b[A-Z][a-z]+\\s*$", s[:m.start()]) and not s[m.end():].strip():
''',
    '''        if not ok and re.search(r"\\b(?:TSAs?|transmission security agreements?)\\s+(?:of|for|totaling)\\s*(?:approximately\\s+|about\\s+|over\\s+|~\\s*)?$", before, re.I):
            ok, why, words = True, "", ("TSAs of", "before")  # session 26023 (mend 79): "ComEd Announces New TSAs of 6.5+ GW"
        if re.fullmatch(r"1\\s*(?:GW|MW)", m.group(0)) and re.search(r"\\b[A-Z][a-z]+\\s*$", s[:m.start()]) and not s[m.end():].strip():
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 79 applied")
