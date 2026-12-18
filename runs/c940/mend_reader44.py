"""Chain 940 (session 26023): mend 44 of runs/c925/large_load_rows.py, from the load kind read whole for the rows
that name other load (43 distinct rows, runs/c940/kind_read.out).
- Pinnacle West's slides of January and February 2022: "Building 1M sq ft manufacturing facility in Casa Grande Data
  centers are projected to create up to 640 MW of capacity needs by 2035": the 640 MW is the data centers'; it read
  "data centers and other load" from the slide item before. CenterPoint's "increased its data center load forecast,
  now expecting to energize 8 gigawatts of projects" read the same from "industrial load" earlier. On the words before
  a figure, when both are named and data centers are named nearer the figure, the figure is the data centers'.
- Exelon's measure (chain 900's reader), "committed data center pipeline, as of Q4 2025 (excludes other large load)":
  other load an "excludes" leaves out is not the figure's kind.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader44.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    for side, t in (("after", after[:100]), ("before", before[-100:])):\n'
     '        nd, dc = NONDC.search(t), DC.search(t)\n',
     '    for side, t in (("after", after[:100]), ("before", before[-100:])):\n'
     '        t = re.sub(r"\\bexclud(?:es|ing)\\s+(?:other large[- ]loads?|other load)", " ", t, flags=re.I)  # session 26023 (mend 44)\n'
     '        nd, dc = NONDC.search(t), DC.search(t)\n'
     '        if side == "before" and nd and dc and not nd.group(0).lower().startswith("non"):\n'
     '            if max(m.start() for m in DC.finditer(t)) > max(m.end() for m in NONDC.finditer(t)):\n'
     '                return f"data centers (the words {side} it, nearest)"  # session 26023 (mend 44): Pinnacle\'s 640 MW\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 44: {len(EDITS)} edits")
