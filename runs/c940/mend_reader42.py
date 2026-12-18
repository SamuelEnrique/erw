"""Chain 940 (session 26023): mend 42 of runs/c925/large_load_rows.py, from eye read 12 (seed 94012, table41, K47).
- FirstEnergy's release of 28 July 2026: "Data center demand (contracted and pipeline) increased 30% since first
  quarter, with contracted demand at 6.4 GW; West Virginia demand up 137% to 4.3 GW": the company's 6.4 GW took West
  Virginia, which the sentence names for the 4.3 GW only. A state named in "<state> demand up N% to <figure>" now
  counts only for that figure. In table41 it reaches this row only.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader42.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    s_st = re.sub(r"\\b(?:primarily|mostly|largely) in (?:[A-Z][a-z]+(?: [A-Z][a-z]+)?(?:,? and |, )?)+", " ", s)  # 26023: where most of it is\n',
     '    s_st = re.sub(r"\\b(?:primarily|mostly|largely) in (?:[A-Z][a-z]+(?: [A-Z][a-z]+)?(?:,? and |, )?)+", " ", s)  # 26023: where most of it is\n'
     '    for m42 in re.finditer(r"\\b(?:[A-Z][a-z]+ )?[A-Z][a-z]+ demand up \\d+%\\s*to\\s*~?\\s*[\\d.,]+", s_st):  # 26023: mend 42\n'
     '        if not m42.start() <= pos <= m42.end() + 1:\n'
     '            s_st = s_st[:m42.start()] + " " * (m42.end() - m42.start()) + s_st[m42.end():]\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 42: {len(EDITS)} edits")
