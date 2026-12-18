"""Mend 87 (session 26023, eye read 45, K58). FirstEnergy's state slides of 8 November 2024 name their state only by
a customer count with its postal code ("NJ 1.2M NJ customers"), so the New Jersey slide's 2,700 MW of large load
studies and 30 MW of data center peak load had no state, while the Ohio slide ("2.1M Ohio customers") had OH. A count
of customers with one state's postal code ("1.2M NJ customers") now gives that state when the sentence names no state,
commission or place; a slide that counts two states' customers ("553K WV & 289K MD customers") still gives none."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''                  if m.group(1) in set(STATES.values())})  # session 26023 (mend 85): "near Leola, SD"
''',
    '''                  if m.group(1) in set(STATES.values())})  # session 26023 (mend 85): "near Leola, SD"
    ccs = sorted({m.group(1) for m in re.finditer(r"\\b\\d[\\d.,]*\\s*[KM]\\+?\\s+([A-Z]{2})\\b(?=(?:\\s*(?:&|and)\\s*\\d[\\d.,]*\\s*[KM]\\+?\\s+[A-Z]{2})*\\s+customers\\b)", s)
                  if m.group(1) in set(STATES.values())})  # session 26023 (mend 87): "1.2M NJ customers"
'''),
    (
    '''        state, sb = pcs[0], "the place the sentence names, with its state"
''',
    '''        state, sb = pcs[0], "the place the sentence names, with its state"
    elif not sts and not cms and not pcs and len(ccs) == 1:
        state, sb = ccs[0], "the state whose customers the sentence counts"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 87 applied")
