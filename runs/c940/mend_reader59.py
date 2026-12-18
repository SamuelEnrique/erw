"""Chain 940 (session 26023), mend 59: runs/c925/build_table.py's FirstEnergy statements. Any "20XXF" in the measure
became the service year, so "long-term pipeline demand, beyond 2029F" (11,130 MW, and 6,115 MW as the deck of July 2025
states February's) was dated 2029. The deck's words are "beyond 2029F": no year. The date words now keep "beyond 2029F"
and the year is left blank. Found by eye read 18's check of chain 900's rows (review C940-82)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            m = re.search(r"\\b(20\\d\\d)F\\b", r["measure"])\n'
     '            if m:\n'
     '                x.update(x_service_date_words=m.group(0), x_service_year=m.group(1))\n',
     '            m = re.search(r"\\b(beyond )?(20\\d\\d)F\\b", r["measure"])\n'
     '            if m:  # session 26023 (mend 59): "beyond 2029F" names no year\n'
     '                x.update(x_service_date_words=m.group(0), x_service_year="" if m.group(1) else m.group(2))\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 59: {len(EDITS)} edits")
