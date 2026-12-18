"""Chain 940 (session 26009): after runs/c940/mend_reader6b.py. The nearest stage word in the sentence does not cross a
slide's bullet that begins a new figure ("2024 Data Center Peak load 160MW+ - 42 large load studies"); "potential power
demand of approximately 300 MW" names a size, not a stage (TEP: "we reached an agreement to serve a data center campus
..."). Each edit must match once.
    python -I runs/c940/mend_reader6c.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    (r'''                                 and not any(min(mm.start(), pos) < f.start() < max(mm.start(), pos) for f in FOOTNOTE.finditer(s))))]''',
     r'''                                 and not any(min(mm.start(), pos) < f.start() < max(mm.start(), pos) for f in FOOTNOTE.finditer(s))
                                 and not any(min(mm.start(), pos) < f.start() < max(mm.start(), pos)  # session 26009
                                             for f in re.finditer("(?:" + BULLET.pattern + r")(?=\s*[\d~+$])", s))))]'''),
    (r'''    ("asked", r"requests?|requested|requesting|seeking|inquir\w+|pipeline|interest|negotiat\w+|discussions|applications?|prospective|potential|"''',
     r'''    ("asked", r"requests?|requested|requesting|seeking|inquir\w+|pipeline|interest|negotiat\w+|discussions|applications?|prospective|"
              r"potential(?! (?:power )?(?:demand|load) of)|"'''),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit not applied: {n} matches for {old[:80]!r}")
    s = s.replace(old, new)
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS)} edits applied")
