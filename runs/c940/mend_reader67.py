"""Chain 940 (session 26023), mend 67: eye read 24 K16. Sempra's deck of 5 November 2026, Oncor's slide "Texas Non-Data
Center Demand Outlook": "... Utility + Government 4 GW YoY increase in active non- 3 23% Other data center L...". The
words after the figure are checked first and "data center" of the next cell made it data centers. A label of other
load that ends right before the figure (within 30 characters, nothing but spaces and a sign between) is the figure's
own, and outweighs the words after it. "Utility + Government" is other load there only (as a label of the words after a
figure it would name the next cell, Oil + Gas's 4 GW in the decks of 5 November 2025 and 26 February 2026)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('    for side, t in (("after", after[:100]), ("before", before[-100:])):\n',
     '    lab = re.search(r"(" + NONDC.pattern + r"|utility\\s*(?:\\+|&|and)\\s*government)[\\s~+>]*$", before[-30:], re.I)  # session 26023 (mend 67)\n'
     '    if lab:  # a slide label of other load right before the figure is its own, before the words after it\n'
     '        return f"not data centers (the label right before it: {lab.group(1)})"\n'
     '    for side, t in (("after", after[:100]), ("before", before[-100:])):\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 67: {len(EDITS)} edits")
