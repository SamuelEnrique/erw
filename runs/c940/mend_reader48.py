"""Chain 940 (session 26023): mend 48 of runs/c925/large_load_rows.py, from the "not stated" rows read whole (116
distinct, runs/c940/notstated_read.out). Otter Tail's earnings release (8-K) of 15 February 2022: "Otter Tail Power received regulatory
approval in the third quarter of 2021 for the addition of a new load with a customer ... Demand from this new customer
is expected to be 100 MW": a new load the regulator approved is under agreement. Its words were not a stage word.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader48.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('                        r"\\bcommitments with customer protections\\b|"  # session 26023 (stage_read S30, Exelon)\n',
     '                        r"\\bcommitments with customer protections\\b|"  # session 26023 (stage_read S30, Exelon)\n'
     '                        r"\\breceived (?:\\w+ ){0,2}approval (?:[\\w,]+ ){0,8}?for the addition of (?:a )?new load\\b|"  # 26023 (mend 48: Otter Tail)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 48: {len(EDITS)} edits")
