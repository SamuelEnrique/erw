"""Chain 940 (session 26023): mend 34 of runs/c925/large_load_rows.py, from the "under agreement" read (S4 of
runs/c940/stage_read_under_agreement.out). AES's release of 1 August 2024: "we signed 2.2 GW of new agreements with
data center hyperscalers, and our backlog of signed Power Purchase Agreements is now 12.6 GW": the new agreements are
power sales to the hyperscalers, counted in the PPA backlog the same clause names; not load. The reader already drops
the 12.6 GW ("not load: Power Purchase"). One narrow rule: a figure "of new agreements with ... hyperscalers" whose own
clause names power purchase agreements is a power sale.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader34.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    if re.match(r"\\s*average capacity\\b", after, re.I):\n',
     '    if re.match(r"\\s*of new (?:agreements|contracts) with (?:data center )?hyperscalers\\b[^.;]{0,80}\\bPower Purchase Agreements?\\b", after, re.I):\n'
     '        return False, "a power sale, not load"  # session 26023 (stage_read_under_agreement S4: AES, 1 August 2024)\n'
     '    if re.match(r"\\s*average capacity\\b", after, re.I):\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 34: {len(EDITS)} edits")
