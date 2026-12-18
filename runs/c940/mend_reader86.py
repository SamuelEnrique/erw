"""Mend 86 (session 26023, grid labels by state and parent). The grid column holds EIA-861's balancing-authority codes
(CISO, SWPP, MISO, PJM; ERCOT from the reader's Texas list), but an ISO named in the sentence kept the ISO's own name:
Evergy's 250 MW and 1,400 MW and NorthWestern's 500 MW of 2026 read "SPP" while Evergy's other rows read "SWPP", one
grid under two labels. An ISO named in a sentence now takes EIA-861's code: SPP is SWPP, CAISO is CISO, NYISO is
NYIS, ISO-NE is ISNE (PJM, MISO and ERCOT unchanged). Mend 46's test, the named company's grid against the ISO named,
now compares like with like."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]
''',
    '''    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]
    code = {"SPP": "SWPP", "CAISO": "CISO", "NYISO": "NYIS", "ISO-NE": "ISNE"}  # session 26023 (mend 86): EIA-861's codes
'''),
    (
    '''named[3][0] != isos[0] and not re.search(dict(ISO)[isos[0]], clause_of(s, pos, pos + 1)):''',
    '''named[3][0] != code.get(isos[0], isos[0]) and not re.search(dict(ISO)[isos[0]], clause_of(s, pos, pos + 1)):'''),
    (
    '''        grid, gb = isos[0], "named in the sentence"
''',
    '''        grid, gb = code.get(isos[0], isos[0]), "named in the sentence"
'''),
    (
    '''        grid, gb = "", "not stated" if not isos else "several named: " + ";".join(isos)
''',
    '''        grid, gb = "", "not stated" if not isos else "several named: " + ";".join(code.get(x, x) for x in isos)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 86 applied")
