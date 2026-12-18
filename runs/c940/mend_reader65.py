"""Chain 940 (session 26023), mend 65: eye read 22 K51. Edison's slides of 2024 and 2025: "2022 Distribution System Plan
2024 Distribution System Plan +4.2 GW +5.6 GW EV Load Non-EV Load ...Now expect 35% higher 10-year load growth": the
+5.6 GW is the system's ten-year load growth forecast, not a large load (its +4.2 GW twin was already left out, eye read
21 N19). A figure followed by the chart legend "EV Load" is not load."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            ok, why = False, "not load: a plant\'s ownership share"  # session 26023 (mend 58): Colstrip\'s 222 MW and 370 MW\n',
     '            ok, why = False, "not load: a plant\'s ownership share"  # session 26023 (mend 58): Colstrip\'s 222 MW and 370 MW\n'
     '        if ok and re.match(r"\\s*EV Load\\b", s[m.end():]):  # session 26023 (mend 65): Edison\'s "+5.6 GW EV Load Non-EV Load"\n'
     '            ok, why = False, "not load: a system load forecast (EV and non-EV load)"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 65: {len(EDITS)} edits")
