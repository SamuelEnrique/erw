"""Chain 940 (session 26023): mend 58 of runs/c925/large_load_rows.py, from the Known limits read whole (C940-66 and eye
read 15 K44). NorthWestern's slides of 2025 on Colstrip: "760 MW Existing Ownership Montana Average Load 222 MW 222 MW
370 MW Avista & Puget Sound Energy 1400 MW Montana Peak Load + Planning Reserve". The 222 MW and 370 MW are the shares
of Colstrip Units 3 and 4 that NorthWestern takes from Avista and Puget (15% and 25%), generation, yet were taken as
load asked (8 rows), from the chart's "Montana Average Load" label. A figure with "ownership" in the 120 characters
before it is a plant's share, not load; so is a run of bare MW figures named to two companies joined by "&" after
it, within 800 characters of an ownership change in percent ("Increased ownership (from 15% to 55%)", the earlier
slides).
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader58.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            ok, why = False, "a chart title\'s footnote mark and unit, not a figure"  # session 26023 (mend 55): "Large Load Pipeline 1 GW"\n',
     '            ok, why = False, "a chart title\'s footnote mark and unit, not a figure"  # session 26023 (mend 55): "Large Load Pipeline 1 GW"\n'
     '        if ok and (re.search(r"\\bownership\\b", s[max(0, m.start() - 120):m.start()], re.I) or (\n'
     '                re.search(r"\\bownership \\(from \\d+% to \\d+%\\)", s[max(0, m.start() - 800):m.start()], re.I) and\n'
     '                re.match(r"(?:\\s*[\\d,.]+\\s*MW)*\\s+[A-Z][\\w.]*(?: [A-Z][\\w.]*)* & [A-Z]", s[m.end():]))):  # or the sellers named after\n'
     '            ok, why = False, "not load: a plant\'s ownership share"  # session 26023 (mend 58): Colstrip\'s 222 MW and 370 MW\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 58: {len(EDITS)} edits")
