"""Chain 940 (session 26023): mend 55 of runs/c925/large_load_rows.py, from the rows marked another body's read again
on table53 (runs/c940/whose_read53.out). NextEra's merger slides of 18 May 2026 end a chart's text with its title, its
footnote mark and its unit: "NextEra Energy Resources Dominion VA FPL Large Load Pipeline 1 GW" (the raw text goes on
"The combined company has an opportunity ..."; the next chart reads "Top 10 Electric Generation Owners in the U.S. 1 GW
225 - 260+ ..."). The reader took "1 GW" as a pipeline of 1 GW. A bare "1 GW" or "1 MW" after a title word, with
nothing after it in the text, is a chart title's footnote mark and unit, not a figure. Of the table's 22 distinct bare
"1" figures, only this one has that shape.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader55.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        ok, why = is_load(words, before, after, prev=i > 0)\n',
     '        ok, why = is_load(words, before, after, prev=i > 0)\n'
     '        if re.fullmatch(r"1\\s*(?:GW|MW)", m.group(0)) and re.search(r"\\b[A-Z][a-z]+\\s*$", s[:m.start()]) and not s[m.end():].strip():\n'
     '            ok, why = False, "a chart title\'s footnote mark and unit, not a figure"  # session 26023 (mend 55): "Large Load Pipeline 1 GW"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 55: {len(EDITS)} edits")
