"""Chain 940 (session 26023): each parent's figure per stage as the review and the grid view would show it (the latest
filing's largest single figure), printed with its words for reading by eye. Writes runs/c940/top_read.csv.
    python -I runs/c940/top_read.py runs/c940/table25
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["status"] != "none named"]
best = {}
for r in rows:
    k = (r["x_parent"], r["status"])
    b = best.get(k)
    if b is None or (r["event_date"], float(r["mw"])) > (b["event_date"], float(b["mw"])):
        best[k] = r
want = {r["x_sentence_sha1"] for r in best.values()}
sent = {}
for fn in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(fn, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode()).hexdigest()
        if h in want:
            sent[h] = re.sub(r"\s+", " ", rec["sentence"])
w = csv.writer(open(os.path.join(HERE, "top_read.csv"), "w", newline="", encoding="utf-8"), lineterminator="\n")
w.writerow(["n", "event_id", "parent", "status", "filed", "mw", "parties", "stage_words", "reader", "verdict", "note"])
for n, (k, r) in enumerate(sorted(best.items()), 1):
    s = sent.get(r["x_sentence_sha1"], "")
    m = re.search(r"(?<![\d.,])" + re.escape(r["x_value_as_written"]) + r"(?![\d.,]\d)", s) if s else None
    i = m.start() if m else 0
    print(f"T{n} {k[0]} | {k[1]} | {r['event_date'][:10]} mw={r['mw']} [{r['x_stage_words']}] {r['parties']} | {r['x_reader'][:28]}")
    print("    ", (s[max(0, i - 170):i + 90] if s else "(" + r["x_measure_words"][:120] + ")"))
    w.writerow([n, r["event_id"], k[0], k[1], r["event_date"][:10], r["mw"], r["parties"], r["x_stage_words"], r["x_reader"][:40], "", ""])
