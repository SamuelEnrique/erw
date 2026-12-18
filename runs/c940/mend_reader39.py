"""Chain 940 (session 26023): mend 39 of runs/c925/large_load_rows.py, from eye read 11 (K17, a Known limit).
- Exelon's slides of 1 August 2024: "... Illinois' Compass Datacenters Hyperscale Campus 8 Maryland's Baltimore
  Peninsula Revitalization Three 115/13kV substations accommodating 100 MWs of new and existing customer load": the
  figure was named to ComEd, the company named nearest (after the figure, in another panel); but the slide's panel
  names its state in the possessive just before the figure ("Maryland's", within 150 characters), and ComEd serves no
  part of Maryland. When the last state so named differs from the named company's one state, the figure is not given
  to the named company (it falls to the parent, as a figure with no company named does).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader39.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('                    if best is None or d < best[0]:\n'
     '                        best = (d, (name, w, st, ba))\n'
     '        if best:\n'
     '            break\n'
     '    named = best[1] if best else None\n',
     '                    if best is None or d < best[0]:\n'
     '                        best = (d, (name, w, st, ba), txt[max(0, p - 150):p])\n'
     '        if best:\n'
     '            break\n'
     '    named = best[1] if best else None\n'
     '    if named and len(named[2]) == 1:  # session 26023: the state a slide panel names in the possessive just before the figure\n'
     '        poss = sorted((m.start(), c) for nm, c in STATES.items() for m in re.finditer(r"(?<!West )\\b" + nm + r"(?:\'s|\\u2019s|\'(?=\\s))", best[2]))\n'
     '        if poss and poss[-1][1] != named[2][0]:\n'
     '            named = None\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 39: {len(EDITS)} edits")
