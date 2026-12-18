"""Mend 73 (session 26023, eye read 30 K16): a slide's "Government: 4 requests totaling to 14MW" is government load.
A label of other load, a colon, a count of requests and "totaling" right before the figure is the figure's own."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        return f"not data centers (the label right before it: {lab.group(1)})"
''',
    '''        return f"not data centers (the label right before it: {lab.group(1)})"
    glab = re.search(r"\\b(government|utility|crypto\\w*|oil\\s*(?:\\+|&|and)\\s*gas|other large[- ]loads?)\\s*:\\s*\\d[\\d,]*\\s+requests?\\s+totaling(?:\\s+to)?\\s*[~]?$",
                     before[-60:], re.I)  # session 26023 (mend 73): "Government: 4 requests totaling to"
    if glab:
        return f"not data centers (the label right before it: {glab.group(1)})"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 73 applied")
