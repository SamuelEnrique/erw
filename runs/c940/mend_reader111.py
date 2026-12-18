"""Mend 111 (session 26023, the read of every Ameren row, C940-173). Ameren's 10-Q of 6 November 2026: "Construction
agreements have been signed with developers representing an additional 1.2 gigawatts of demand that has not been
secured through electric service agreements." The row was under agreement, rightly (construction agreements signed),
but its stage words were "electric service agreements", the agreements the sentence says it lacks. Stage words after
"not been secured (signed, executed, contracted) through (under, by, with)" are denied, as "without" already is."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''    return bool(NEG.search(pre)) or (bool(FUTURE.search(pre))''',
     '''    if re.search(r"\\bnot (?:yet )?been (?:secured|signed|executed|contracted|covered)\\s+(?:through|under|by|with|in)\\s+(?:any |an? |the )?$",
                 text[max(0, mm.start() - 50):mm.start()], re.I):
        return True  # mend 111: "1.2 gigawatts of demand that has not been secured through electric service agreements"
    return bool(NEG.search(pre)) or (bool(FUTURE.search(pre))'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 111 applied")
