"""Chain 940 (session 26023): the generic reader's rows left "not stated", with any stage word within 100 characters
of the figure, printed for reading by eye. Writes runs/c940/notstated_scan.csv.
    python -I runs/c940/notstated_scan.py runs/c940/table20
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
STAGE = re.compile(r"\b(?:agreements?|contract\w*|signed|executed|requests?|requested|pipeline|queue|stud(?:y|ies|ied)|"
                   r"energiz\w*|in service|online|on-line|interconnect\w*|commitment\w*|committed|letters? of intent|"
                   r"negotiat\w*|discussions|applications?|approved|serving|served|connected|construction)\b", re.I)
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["status"] == "not stated" and r["x_reader"].startswith("runs/c925/large_load_rows.py")]
want = {r["x_sentence_sha1"] for r in rows}
sent = {}
for fn in glob.glob(os.path.join(C925, "extract", "*.jsonl")):
    for ln in open(fn, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode()).hexdigest()
        if h in want:
            sent[h] = re.sub(r"\s+", " ", rec["sentence"])
w = csv.writer(open(os.path.join(HERE, "notstated_scan.csv"), "w", newline="", encoding="utf-8"), lineterminator="\n")
w.writerow(["n", "event_id", "slug", "filed", "mw", "stage_words_near", "verdict", "note"])
n = 0
for r in rows:
    s = sent.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"(?![\d.,]\d)", s)
    if not m:
        continue
    win = s[max(0, m.start() - 100):m.end() + 100]
    near = sorted({x.group(0).lower() for x in STAGE.finditer(win)})
    if not near:
        continue
    n += 1
    print(f"N{n} {r['x_slug']} {r['event_date'][:10]} mw={r['mw']} near={near}")
    print("   ", s[max(0, m.start() - 230):m.end() + 90])
    w.writerow([n, r["event_id"], r["x_slug"], r["event_date"][:10], r["mw"], " ".join(near), "", ""])
print(f"{n} of {len(rows)} not-stated rows have a stage word within 100 characters", file=sys.stderr)
