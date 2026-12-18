"""Chain 940 (session 26023): mend 29 of runs/c925/large_load_rows.py, from reading the "asked" rows whose stage words
are weak (potential, opportunities, interest, proposed, prospective: 90 rows of table28,
runs/c940/stage_read_asked_weak.csv; 73 right). Two narrow rules:
- "18 GW Commitments with Customer Protections" (Exelon's slide of 12 February 2026, S30): commitments are under
  agreement, as Exelon's own reading of the same slide in May gives (chain 900's reader: "committed");
- "Current plan includes: Data center load of 600 MW by 2030 ... Upside Opportunities" (Black Hills's slides, S5,
  S6): the load in the company's current plan is not stated, not an opportunity (the opportunities are the next part).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader29.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)\n',
     '                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)\n'
     '                        r"\\bcommitments with customer protections\\b|"  # session 26023 (stage_read S30, Exelon)\n'),
    ('            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (eye10 K7): "load forecast, now expecting to energize 8 gigawatts"\n',
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (eye10 K7): "load forecast, now expecting to energize 8 gigawatts"\n'
     '        if re.search(r"\\bCurrent plan includes:?\\s+Data center load of\\s*(?:approximately\\s+|about\\s+|~\\s*)?$", before, re.I):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (stage_read S5, S6): the plan\'s own load (Black Hills)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 29: {len(EDITS)} edits")
