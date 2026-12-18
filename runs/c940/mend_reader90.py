"""Mend 90 (session 26023, the read of rows with no service date whose figure a year follows). NorthWestern's slides list
each Montana data-center load as an item of fields: "Company: Sabey Data Centers ▪ Load: 50 MW expected to grow to 250 MW
▪ Start Date: Mid-2027 ▪ Agreement Status: ...". The date search stops at the next bullet, so the item's own "Start Date"
field was never read and every first load had no service date. The "Start Date" (or "Targeted Start Date") field right
after an item's "Load:" (or "Study Load:") now dates that item's first load, the figure right after "Load:". The load it
grows to keeps its own date words, if any ("growing to 500MW by 2030"); a start date is not that figure's. The field is
read in the sentence after the figure, past the load it grows to, up to the item's next field."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''        if not date_words:  # session 26023 (mend 70): "growth through 2033 of +4,000MW"
''',
    '''        if not date_words and re.search(r"\\b(?:Study\\s+)?Load:\\s*$", before):  # session 26023 (mend 90): an item's start date
            sd = re.match(r"[^\\u25aa\\u2022\\u2713]{0,80}?\\u25aa\\s*((?:Targeted\\s+)?Start\\s+Date:\\s*(?:(?:Early|Mid|Late)[-\\s]?|"
                          r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\\s+)?((?:19|20)\\d\\d))\\b", s[b:b + 200])
            if sd:
                date_words, year = sd.group(1), sd.group(2)
        if not date_words:  # session 26023 (mend 70): "growth through 2033 of +4,000MW"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 90 applied")
