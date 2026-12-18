"""Chain 940 (session 26023), mend 117: a sub-bullet ("\u25e6 2.1 GW of data center growth at AES Ohio; and") is kept in the
extract as its own sentence with no text before it, while its lead-in ("\u2022 We were awarded or signed 6.8 GW of new
contracts, including ... data center load growth at our US utilities ...:") is the record just before, of the same
document. Such a sub-bullet, with no context of its own, now takes the last lead-in bullet of its document as the text
read before it, when only sub-bullets lie between."""
p = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(p, encoding="utf-8").read()
EDITS = [(
"""    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".jsonl"):
            continue
        for ln in open(os.path.join(d, fn), encoding="utf-8"):
            rec = json.loads(ln)
            k = (rec["accession"], rec["filed"], rec["sentence"])
""",
"""    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".jsonl"):
            continue
        lead = None  # session 26023 (mend 117): the last lead-in bullet of the document, for the sub-bullets after it
        for ln in open(os.path.join(d, fn), encoding="utf-8"):
            rec = json.loads(ln)
            sub = rec["sentence"].lstrip().startswith("\\u25e6")
            if sub and not rec.get("context") and lead and (lead["accession"], lead.get("doc_url")) == (rec["accession"], rec.get("doc_url")):
                rec = dict(rec, context=lead["sentence"])
            elif not sub:
                lead = rec if rec["sentence"].lstrip().startswith("\\u2022") else None
            k = (rec["accession"], rec["filed"], rec["sentence"])
""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")

# Part 2: the lead-in's own words, "awarded or signed 6.8 GW of new contracts" (a figure between the verb and its noun).
s = open(p, encoding="utf-8").read()
a = """                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)
"""
b = """                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)
                        r"\\b(?:signed|executed)(?:\\s+or\\s+awarded)?\\s+(?:~\\s*|approximately\\s+|about\\s+)?[\\d.,]+\\+?\\s*(?:GW|MW|gigawatts?|megawatts?)s?\\s+of\\s+(?:\\w+\\s+){0,2}(?:agreements?|contracts?)\\b|"  # mend 117 (AES)
"""
assert s.count(a) == 1
s = s.replace(a, b, 1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok 2")
