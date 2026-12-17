"""Chain 940 (session 26023): mend 19 of runs/c925/large_load_rows.py, from reading by eye every kept row whose stage
came from the sentence before (52 rows of table18, runs/c940/inherit_read.csv; 19 not right). Four narrow faults:
- MDU's "the NDPSC unanimously approved the Company's electric service agreement request": the "request" of an
  agreement request is no stage of its own (five rows read as asked);
- "All-time peak demand record of 85 GW", "the current peak hourly demand record of 85,508 MW": a peak;
- CenterPoint's "15 large 27 megawatt ("MW") to 32 MW temporary emergency electric energy [facilities]": generation;
- "transmission upgrades ... to enable approximately 4 gigawatts of new load", "transmission projects ... which are
  expected to support approximately 14 gigawatts of new large load": what transmission can carry, not load.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader19.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    ("asked", r"requests?|requested|requesting|',
     '    ("asked", r"(?<!agreement )requests?|requested|requesting|'),
    ('r"combined heat and power|\\bCHP\\b|\\bTEEEF\\b|emergency (?:electric )?energy facilit\\w*|charging|"',
     'r"combined heat and power|\\bCHP\\b|\\bTEEEF\\b|emergency (?:electric )?energy facilit\\w*|temporary emergency|charging|"'),
    ('    if REACH.search(before):  # "generation additions ... capable of supporting about 2.4 GW of this demand" (K16)\n',
     '    if re.search(r"\\btransmission\\b[^.;]{0,140}?\\b(?:to enable|expected to support)\\s+(?:approximately\\s+|about\\s+|up to\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "what transmission can carry, not load"  # session 26023 (inherit_read I47, I49; eye8 K33)\n'
     '    if re.search(r"\\bpeak (?:hourly )?(?:load|demand) record (?:of|at)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "a peak, not large load"  # session 26023 (inherit_read I44, I48): "peak demand record of 85 GW"\n'
     '    if REACH.search(before):  # "generation additions ... capable of supporting about 2.4 GW of this demand" (K16)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 19: {len(EDITS)} edits")
