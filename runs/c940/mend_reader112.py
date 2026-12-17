"""Mend 112 (session 26023, the read of the small companies' rows, C940-175). IDACORP's 10-K for 2021 and three 10-Qs
of 2022: "Idaho Power received approximately 2,000 MW of potential customer interest from this industry", the industry
being "commercial and industrial cryptocurrency mining operations" in the sentence before; Otter Tail's 100 MW of 15
February 2022, a customer in "crypto mining"; ConEd's 47 MW of 5 November 2026 in a list under "Electrification". Mend 89
reads data centers from the text before the sentence; other load named there was not read, so these rows were "data
centers not named". When the sentence names no kind and the text read before it names other load but not data
centers, the row is not data centers, by that text. 6 rows."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''    if DC.search(ctx):  # session 26023 (mend 89): the label says where data centers are named
        return "large load; the text read before it names data centers"
''',
     '''    if DC.search(ctx):  # session 26023 (mend 89): the label says where data centers are named
        return "large load; the text read before it names data centers"
    if NONDC.search(ctx):  # mend 112: "potential customer interest from this industry", cryptocurrency mining before it
        return f"not data centers (the text read before it: {NONDC.search(ctx).group(0)})"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 112 applied")
