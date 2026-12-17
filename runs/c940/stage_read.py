"""Chain 940 (session 26023): every row of one status, printed with its words for reading by eye (the stage the mends
moved most). Writes runs/c940/stage_read_<status>.csv.
    python -I runs/c940/stage_read.py runs/c940/table27 "in study"
    python -I runs/c940/stage_read.py runs/c940/table28 asked "potential|opportunit"   (only rows whose stage words match)
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
status = sys.argv[2]
words = re.compile(sys.argv[3], re.I) if len(sys.argv) > 3 else None
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["status"] == status and (words is None or words.search(r["x_stage_words"]))]
rows.sort(key=lambda r: (r["x_parent"], r["event_date"], float(r["mw"])))
want = {r["x_sentence_sha1"] for r in rows}
sent = {}
for fn in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(fn, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode()).hexdigest()
        if h in want:
            sent[h] = re.sub(r"\s+", " ", rec["sentence"])
tag = status.replace(" ", "_") + ("_" + re.sub(r"\W+", "_", sys.argv[3]).strip("_") if words else "")
w = csv.writer(open(os.path.join(HERE, "stage_read_" + tag + ".csv"), "w", newline="", encoding="utf-8"), lineterminator="\n")
w.writerow(["n", "event_id", "parent", "status", "filed", "mw", "parties", "stage_words", "stage_basis", "reader", "verdict", "note"])
for n, r in enumerate(rows, 1):
    s = sent.get(r["x_sentence_sha1"], "")
    m = re.search(r"(?<![\d.,])" + re.escape(r["x_value_as_written"]) + r"(?![\d.,]\d)", s) if s else None
    i = m.start() if m else 0
    print(f"S{n} {r['x_parent'][:22]} | {r['event_date'][:10]} mw={r['mw']} [{r['x_stage_words']}]({r['x_stage_basis']}) {r['parties'][:30]} | {r['x_reader'][:20]}")
    print("    ", (s[max(0, i - 160):i + 100] if s else "(" + r["x_measure_words"][:120] + ")"))
    w.writerow([n, r["event_id"], r["x_parent"], status, r["event_date"][:10], r["mw"], r["parties"], r["x_stage_words"], r["x_stage_basis"], r["x_reader"][:40], "", ""])
