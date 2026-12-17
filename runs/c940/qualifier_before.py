"""Chain 940 (session 26023): for the generic reader's rows with no qualifier, the word right before the figure in its
sentence, tallied, to find a qualifier form the reader's QUAL does not know ("approx.", "∼", "≈", "circa", "almost").
Reads the table and runs/c925/extract; writes nothing.
    python -I runs/c940/qualifier_before.py TABLE_DIR > runs/c940/probe_ns/qualifier_before.out
"""
import csv, glob, hashlib, json, os, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(here, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
c = Counter()
ex = {}
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["x_qualifier"] or "c925" not in r["x_reader"] and "large_load_rows" not in r["x_reader"]:
        continue
    t = sent.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"\s*\+?\s*(?:MW|GW|megawatt|gigawatt)", t, re.I) if v else None
    if not m:
        c["(figure not found)"] += 1
        continue
    w = re.findall(r"\S+", t[max(0, m.start() - 30):m.start()])
    k = w[-1].lower() if w else "(start)"
    c[k] += 1
    ex.setdefault(k, f"{r['event_id'][5:]} {r['x_slug']} ...{t[max(0, m.start() - 60):m.end() + 20]}")
for k, n in c.most_common():
    print(f"{n:4d} {k!r:28} {ex.get(k, '')[:170]}")
print("rows:", sum(c.values()))
