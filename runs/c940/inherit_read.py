"""Chain 940 (session 26023): every kept row whose stage came from the sentence before (x_stage_basis), printed with
the end of the sentence before and the figure's own window, for reading by eye. Writes runs/c940/inherit_read.csv.
    python -I runs/c940/inherit_read.py runs/c940/table18
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["x_stage_basis"] == "the sentence before"]
want = {r["x_sentence_sha1"] for r in rows}
sent = {}
for fn in glob.glob(os.path.join(C925, "extract", "*.jsonl")):
    for ln in open(fn, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode()).hexdigest()
        if h in want:
            sent[h] = rec
w = csv.writer(open(os.path.join(HERE, "inherit_read.csv"), "w", newline="", encoding="utf-8"), lineterminator="\n")
w.writerow(["n", "event_id", "slug", "filed", "mw", "status", "stage_words", "verdict", "note"])
for n, r in enumerate(rows, 1):
    rec = sent.get(r["x_sentence_sha1"])
    s = re.sub(r"\s+", " ", rec["sentence"]) if rec else "(sentence not found)"
    c = re.sub(r"\s+", " ", rec.get("context", "")) if rec else ""
    i = s.find(r["x_value_as_written"])
    print(f"I{n} {r['x_slug']} {r['event_date'][:10]} mw={r['mw']} {r['status']} [{r['x_stage_words']}]")
    print("   CTX:", c[-230:])
    print("   S:", s[max(0, i - 200):i + 140])
    w.writerow([n, r["event_id"], r["x_slug"], r["event_date"][:10], r["mw"], r["status"], r["x_stage_words"], "", ""])
