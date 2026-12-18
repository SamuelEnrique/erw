"""Chain 940 (session 26023): mend 18 of runs/c925/large_load_rows.py, from the targeted scan of figures left out as
"no load word beside the figure" near data-center words (runs/c940/noloadword_scan.py on table17):
- PPL's "the economic development pipeline in the LG&E and KU service territories grew to 13.7 GW" (and 14.7 GW): an
  economic development pipeline is a pipeline of new load;
(FirstEnergy's "4 large load studies >500MW in 2024 estimated at +2,700MW" is load in study too, but the reader's words
before 2,700MW begin after 500MW, so no narrow rule reaches it: a known limit.)
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader18.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        return True, ""  # session 26020 (eye6 D46): "600 MW by 2030 driven by ... Meta\'s new AI data center"\n',
     '        return True, ""  # session 26020 (eye6 D46): "600 MW by 2030 driven by ... Meta\'s new AI data center"\n'
     '    if re.search(r"\\beconomic development pipeline\\b[^.;]{0,140}?\\b(?:grew|grow|increased|rose) to\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return True, ""  # session 26023 (the scan of left-out figures): PPL\'s Kentucky pipeline\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 18: {len(EDITS)} edit")
