"""Chain 940 (session 26023): mend 40 of runs/c925/large_load_rows.py, from reading whole the utility of every row a
parent with several operating companies names by a company (106 rows, runs/c940/whose_read.out).
- Two operating companies named together, joined by "and", own the figure together: Alliant's "IPL's and WPL's
  currently executed electric service agreements include ... approximately 2.1 gigawatts" and "Interstate Power and
  Light Company (IPL) and Wisconsin Power and Light Company (WPL) have 3.4 gigawatts", and PPL's "Louisville Gas and
  Electric Company (LG&E) and Kentucky Utilities Company (KU) service territories grew to 13.7 GW", were each named
  to the company named last. When the company named nearest is joined by "and" to another of the parent's companies
  (within 40 characters either side of the "and", in the figure's own sentence), the figure falls to the parent.
- Southern Company's 10-K of 19 February 2026: "the traditional electric operating companies have contracted ... approximately
  nine GWs of electric load" was named to Georgia Power, from the sentences before. A sentence naming the
  traditional electric operating companies together gives its figure to the parent.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader40.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    best = None\n',
     '    best = None\n'
     '    hits = []  # session 26023: every company name found in the figure\'s own sentence, for mend 40\n'),
    ('                for mm in re.finditer(r"(?<![\\w&])" + re.escape(w) + r"(?![\\w&])", txt):\n'
     '                    d = abs(mm.start() - p)\n',
     '                for mm in re.finditer(r"(?<![\\w&])" + re.escape(w) + r"(?![\\w&])", txt):\n'
     '                    if where == "s":\n'
     '                        hits.append((mm.start(), mm.end(), name, txt))\n'
     '                    d = abs(mm.start() - p)\n'),
    ('        if poss and poss[-1][1] != named[2][0]:\n'
     '            named = None\n',
     '        if poss and poss[-1][1] != named[2][0]:\n'
     '            named = None\n'
     '    if named:  # session 26023: two of the parent\'s companies named together own the figure together\n'
     '        own = [h for h in hits if h[2] == named[0]]\n'
     '        oth = [h for h in hits if h[2] != named[0]]\n'
     '        for a1 in own:\n'
     '            if any(re.fullmatch(r"[^.;\\u2022]{0,40}\\band\\b[^.;\\u2022]{0,40}", a1[3][min(a1[1], b1[1]):max(a1[0], b1[0])])\n'
     '                   for b1 in oth if a1[1] <= b1[0] or b1[1] <= a1[0]):\n'
     '                named = None\n'
     '                break\n'
     '    if named and re.search(r"\\btraditional electric operating companies\\b", s):  # session 26023: Southern\'s companies together\n'
     '        named = None\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 40: {len(EDITS)} edits")
