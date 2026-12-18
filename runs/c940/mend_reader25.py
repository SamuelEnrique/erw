"""Chain 940 (session 26023): mend 25 of runs/c925/large_load_rows.py, from reading every row whose x_whose says
another body's (22 rows of table24, runs/c940/whose_read.out): most are ERCOT's system figures on Sempra's slides,
not Oncor's load. Four narrow rules:
- "the current record of 85,508 MW", "1,2 record of 85 GW": a record is a peak (W13, W22);
- "ERCOT forecasts Permian Basin peak load to quadruple to 26.4 GW": a peak load "to ... to" is a peak (W21);
- "ERCOT presentation shows load increasing to Permian Load 152 GW": ERCOT's forecast, not the company's load (W15, W17);
- "nearly double the current 24 GW": an earlier value the filing compares with (W14);
- a slide titled "Update to ERCOT Load Forecast" (Sempra, 7 May 2024, the one such sentence in the extract) holds
  ERCOT's figures only: every figure of it is another body's (its second 85 GW, 152 GW and "Current 41 GW").
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader25.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        return False, "a peak, not large load"  # session 26023 (inherit_read I44, I48): "peak demand record of 85 GW"\n',
     '        return False, "a peak, not large load"  # session 26023 (inherit_read I44, I48): "peak demand record of 85 GW"\n'
     '    if re.search(r"\\brecord (?:of|at)\\s*(?:approximately\\s+|about\\s+|~\\s*)?$|\\bpeak (?:load|demand)\\b[^.;]{0,30}\\bto\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "a peak, not large load"  # session 26023 (whose_read W13, W21, W22: a record; "peak load to quadruple to")\n'
     '    if re.search(r"\\bERCOT\\b[^.;]{0,40}\\bload increasing to\\b[^.;]{0,20}$", before):\n'
     '        return False, "another body\'s forecast, not the company\'s load"  # session 26023 (W15, W17)\n'
     '    if re.search(r"\\b(?:double|triple|quadruple)\\b[^.;]{0,10}\\bthe current\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '        return False, "an earlier value the filing compares with"  # session 26023 (W14: "nearly double the current 24 GW")\n'),
    ('    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]\n',
     '    if re.search(r"\\bUpdate to ERCOT Load Forecast\\b", s):  # session 26023 (whose_read W13 to W17): a slide of ERCOT\'s figures\n'
     '        judged = [(False, "another body\'s forecast, not the company\'s load", w) for (_, _, w) in judged]\n'
     '    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 25: {len(EDITS)} edits")
