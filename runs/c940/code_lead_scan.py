"""Chain 940 (session 26023): rows with no state whose figure's own bullet (the text since the last bullet mark before
it) begins with a state's postal code, and the codes anywhere in that bullet. Reads the table and the extract.
    python -I runs/c940/code_lead_scan.py TABLE_DIR > runs/c940/probe_ns/code_lead_scan.out
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
CODES = "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC".split()
BUL = re.compile(r"[■•▪➢◦●]")
sent = {}
for f in glob.glob("runs/c925/extract/*.jsonl"):
    for l in open(f, encoding="utf-8"):
        d = json.loads(l)
        sent[hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest()] = d["sentence"]
n = 0
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["x_state"] or not r["x_sentence_sha1"]:
        continue
    s = sent.get(r["x_sentence_sha1"], "")
    for m in re.finditer(re.escape(r["x_value_as_written"]) + r"\s*" + re.escape(r["x_unit_as_written"]), s):
        b = [x.end() for x in BUL.finditer(s, 0, m.start())]
        item = s[b[-1] if b else 0:m.start()]
        codes = [c for c in re.findall(r"\b[A-Z]{2}\b", item) if c in CODES]
        lead = re.match(r"\s*([A-Z]{2})\b", item)
        if codes:
            n += 1
            print(f"{r['x_slug']} {r['event_date']} {r['mw']} {r['status']} lead={lead.group(1) if lead and lead.group(1) in CODES else '-'} codes={codes} | {item[-160:]!r}")
            break
print("rows with no state and a postal code in the figure's own bullet:", n)
