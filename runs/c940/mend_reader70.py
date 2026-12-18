"""Chain 940 (session 26023), mend 70: eye read 26 K13. FirstEnergy's Ohio slide of 8 November 2024: "Projected data
center growth through 2033 of +4,000MW, with +1,100MW under agreement": the date stands before the figure and was not
read (dates are looked for after a figure). When no date follows, "by" or "through" and a year, then "of", right before
the figure (nothing else between) is its date."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('            if yf and yf.start() < 40 and not BULLET_SYM.search(after, 0, yf.start()):\n'
     '                date_words, year = yf.group(0), yf.group(1)\n',
     '            if yf and yf.start() < 40 and not BULLET_SYM.search(after, 0, yf.start()):\n'
     '                date_words, year = yf.group(0), yf.group(1)\n'
     '        if not date_words:  # session 26023 (mend 70): "growth through 2033 of +4,000MW"\n'
     '            pd = re.search(r"\\b((?:by|through)\\s+((?:19|20)\\d\\d))\\s+of\\s*[+~]?\\s*$", before[-40:], re.I)\n'
     '            if pd:\n'
     '                date_words, year = pd.group(1), pd.group(2)\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 70: {len(EDITS)} edits")
