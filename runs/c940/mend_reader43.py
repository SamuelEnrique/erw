"""Chain 940 (session 26023): mend 43 of runs/c925/large_load_rows.py, from the service dates read whole (212 distinct
rows with a date, runs/c940/date_read.out). Three dates belonged to another clause:
- AEP's release of 30 July 2026: "six GW of signed load agreements ... bringing total contracted load growth through
  2030 to 69 GW": "through 2030" is the 69 GW's; a date followed only by "to" before the next figure belongs to
  that figure.
- Sempra's slides of 5 November 2025 (Oncor): "606 active requests totaling 226 GW and projects its peak demand to more
  than double by 2031": a date after "its (our, their) peak demand" dates the peak, not the figure (PPL's "4 GW of
  additional peak demand through 2032" keeps its date: the peak there is the figure's own).
- Portland's slides of 17 February 2026: "430 MW Legislation passed in 2025": "passed" dates an event, as "approved" and
  "enacted" already do.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader43.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            if re.search(r"\\b(?:approved|established|filed|announced|signed|executed|entered|adopted|issued|enacted|ordered|"\n',
     '            if re.fullmatch(r"\\s*to\\s*(?:approximately\\s*|about\\s*|~\\s*)?", after[dm.end():], re.I) or \\\n'
     '                    re.search(r"\\b(?:its|our|their) peak demand\\b[^.,;]{0,40}$", after[:dm.start()], re.I):\n'
     '                continue  # session 26023 (mend 43): the date of the next figure, or of a peak\n'
     '            if re.search(r"\\b(?:approved|established|filed|announced|signed|executed|entered|adopted|issued|enacted|passed|ordered|"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 43: {len(EDITS)} edits")
