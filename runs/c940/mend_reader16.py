"""Chain 940 (session 26023): mend 16 of runs/c925/large_load_rows.py, from eye read 7 (K30): AEP's "We currently have
commitments from customers for more than 15 gigawatts of incremental load" took "came online" from the sentence before.
"commitments from customers" is the sentence's own stage: under agreement. One edit; it must match once.
    python -I runs/c940/mend_reader16.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('r"(?:load|service|supply|customer) (?:agreements?|contracts?|commitments?) (?:\\w+ ){0,2}signed|\\bload commitments?\\b|"',
     'r"(?:load|service|supply|customer) (?:agreements?|contracts?|commitments?) (?:\\w+ ){0,2}signed|\\bload commitments?\\b|"\n'
     '                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 16: {len(EDITS)} edit")
