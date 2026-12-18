"""Chain 940 (session 26023): mend 30 of runs/c925/large_load_rows.py, from reading every "not stated" row of table29
(182 rows, runs/c940/stage_read_not_stated.csv; 169 right). Two narrow rules:
- "Projections for electricity demand growth from data centers in the U.S. ... expected to grow to up to 90 GW by 2030"
  (AES's 10-K, S9): a figure for the whole country is not the company's load;
- CenterPoint's slide of 29 September 2025 ("~21GW 2031E ~31GW ... Current peak load(2) Forecasted peak load", S48 to
  S50): a slide of the system's current and forecast peak gives no large load (as mend 25 did for a slide of ERCOT's
  forecast).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader30.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        return False, "an earlier value the filing compares with"  # session 26023 (W14: "nearly double the current 24 GW")\n',
     '        return False, "an earlier value the filing compares with"  # session 26023 (W14: "nearly double the current 24 GW")\n'
     '    if re.search(r"\\bdata centers in the U\\.?S\\.?(?=\\W)[^;]{0,120}$", before):\n'
     '        return False, "a national figure, not the company\'s load"  # session 26023 (stage_read S9: AES\'s 90 GW)\n'),
    ('        judged = [(False, "another body\'s forecast, not the company\'s load", w) for (_, _, w) in judged]\n',
     '        judged = [(False, "another body\'s forecast, not the company\'s load", w) for (_, _, w) in judged]\n'
     '    if re.search(r"\\bCurrent peak load\\b[^.]{0,40}\\bForecasted peak load\\b", s):  # session 26023 (stage_read S48 to S50)\n'
     '        judged = [(False, "a peak, not large load", w) for (_, _, w) in judged]  # a slide of the system\'s peak (CenterPoint)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 30: {len(EDITS)} edits")
