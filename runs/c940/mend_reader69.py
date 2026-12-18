"""Chain 940 (session 26023), mend 69: eye read 25 K18 (Known limits, eye read 14 K49). Oncor's queue table in Sempra's
decks: "Active Requests Load Data Cen ter / IT 356 210 GW Oil + Gas 101 4 GW ...": the data center cell's figure took
"Oil + Gas", the next row's label, from the words after it. A data center label that ends right before the figure, with
at most the row's count of requests between (here 356), is the figure's own, as mend 67's labels of other load are.
"Data Cen ter" (the slide's text splits the word) counts as data centers there."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(P, encoding="utf-8").read()
EDITS = [
    ('        return f"not data centers (the label right before it: {lab.group(1)})"\n',
     '        return f"not data centers (the label right before it: {lab.group(1)})"\n'
     '    dlab = re.search(r"(?<!non-)(?<!non )\\b(data\\s?cen\\s?ters?(?:\\s*/\\s*IT)?)\\s+(?:\\d{1,4}\\s+)?[~]?$", before[-30:], re.I)\n'
     '    if dlab:  # session 26023 (mend 69): a data center label right before the figure, with the row\'s count between\n'
     '        return f"data centers (the label right before it: {dlab.group(1)})"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 69: {len(EDITS)} edits")
