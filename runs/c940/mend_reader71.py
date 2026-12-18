"""Chain 940 (session 26023), mend 71: eye read 26 K39. FirstEnergy's slide of 28 July 2026: "WV Data Center demand(1)
increased 137%, or 2.5 GW, since 1Q26": the 2.5 GW is the increase, not a quantity of load. A figure right after
"increased (grew, rose) N%, or" is a change, and is left out."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            ok, why = False, "not load: a system load forecast (EV and non-EV load)"\n',
     '            ok, why = False, "not load: a system load forecast (EV and non-EV load)"\n'
     '        if ok and re.search(r"\\b(?:increased|grew|rose|up)\\b[^.;]{0,20}?\\d+(?:\\.\\d+)?\\s?%,?\\s*or\\s*[~+]?\\s*$", s[max(0, m.start() - 60):m.start()], re.I):\n'
     '            ok, why = False, "not load: a change (\'increased N%, or\' the figure)"  # session 26023 (mend 71)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 71: {len(EDITS)} edits")
