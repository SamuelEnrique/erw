"""Mend 80 (session 26023, the "not load" figures of sentences that gave rows: S11). A figure followed directly by
"contracted" (or "under contract", "signed") is load when none of the four words before it names a resource; a resource
word further back, in another bullet, no longer decides. CMS's decks of 6 February, 24 April and 31 July 2025 list
"... Benteler Automotive Battery component production $105M investment ~170 jobs Corewell Health ~$80M investment
~240 jobs Switch ~230 MW contracted": the data center's 230 MW was left out as "not load: Battery"."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    near_before = " ".join(re.findall(r"[A-Za-z&'-]+", before)[-12:])
''',
    '''    near_before = " ".join(re.findall(r"[A-Za-z&'-]+", before)[-12:])
    if re.match(r"\\s*(?:contracted|under contract|signed)\\b", after, re.I) and \\
            not NOT_LOAD.search(" ".join(re.findall(r"[A-Za-z&'-]+", before)[-4:])) and not NOT_LOAD.search(after[:40]):
        return True, ""  # session 26023 (mend 80): "Switch ~230 MW contracted", not the battery park two bullets before
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 80 applied")
