"""Mend 89 (session 26023, the consistency read of table88). A row whose words beside the figure name no kind is labelled
"large load; the sentence names data centers" when data centers are named in the sentence or in the text read before it.
Its other label says "not named in the sentence or the text read before it", but this one claimed the sentence: Ameren's
"Construction agreements have been signed with developers representing 3.4 gigawatts of demand" (8 May 2026) names no
data center; the paragraph before it does. The label now says which: "the sentence names data centers" when the
sentence does, "the text read before it names data centers" when only that text does."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    if DC.search(s) or DC.search(ctx):
        return "large load; the sentence names data centers"
''',
    '''    if DC.search(s):
        return "large load; the sentence names data centers"
    if DC.search(ctx):  # session 26023 (mend 89): the label says where data centers are named
        return "large load; the text read before it names data centers"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 89 applied")
