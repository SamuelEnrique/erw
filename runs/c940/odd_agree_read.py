"""Chain 940 (session 26023): the "under agreement" rows whose stage words name no agreement, contract, ESA, TSA, LOA,
signing or execution (committed, construction, approved, not yet served), printed with their words for reading by eye.
Writes runs/c940/odd_agree_read.csv.   python -I runs/c940/odd_agree_read.py runs/c940/table28
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["status"] == "under agreement" and not re.search(r"agreement|contract|esa|tsa|loa|signed|executed", r["x_stage_words"], re.I)]
rows.sort(key=lambda r: (r["x_parent"], r["event_date"], float(r["mw"])))
want = {r["x_sentence_sha1"] for r in rows}
sent = {}
for fn in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(fn, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode()).hexdigest()
        if h in want:
            sent[h] = re.sub(r"\s+", " ", rec["sentence"])
w = csv.writer(open(os.path.join(HERE, "odd_agree_read.csv"), "w", newline="", encoding="utf-8"), lineterminator="\n")
w.writerow(["n", "event_id", "parent", "filed", "mw", "parties", "stage_words", "stage_basis", "reader", "verdict", "note"])
for n, r in enumerate(rows, 1):
    s = sent.get(r["x_sentence_sha1"], "")
    m = re.search(r"(?<![\d.,])" + re.escape(r["x_value_as_written"]) + r"(?![\d.,]\d)", s) if s else None
    i = m.start() if m else 0
    print(f"U{n} {r['x_parent'][:22]} | {r['event_date'][:10]} mw={r['mw']} [{r['x_stage_words']}]({r['x_stage_basis']}) {r['parties'][:30]}")
    print("    ", (s[max(0, i - 150):i + 110] if s else "(" + r["x_measure_words"][:120] + ")"))
    w.writerow([n, r["event_id"], r["x_parent"], r["event_date"][:10], r["mw"], r["parties"], r["x_stage_words"], r["x_stage_basis"], r["x_reader"][:40], "", ""])
