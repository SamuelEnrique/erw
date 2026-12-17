"""Chain 940 (session 26023): rows of the generic reader read "data centers" (in any label) whose own window, 80
characters either side of the figure in its sentence, names other load (the reader's NONDC words) and no data-center
word, and rows read "not data centers" whose window names data centers and no other load. Prints each with its window.
No request, no model.
    python -I runs/c940/kind_window.py TABLE_DIR"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import large_load_rows as R
t = sys.argv[1]
S = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        S.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
n = 0
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if not r["x_reader"].startswith("runs/c925/large_load_rows.py") or not r["x_sentence_sha1"]:
        continue
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"] + " " + r["x_unit_as_written"]
    i = s.find(v)
    if i < 0:
        i = s.find(r["x_value_as_written"])
    if i < 0:
        continue
    w = s[max(0, i - 80): i + len(v) + 80]
    nd, dc = R.NONDC.search(w), R.DC.search(w)
    k = r["x_load_kind"]
    odd = (k.startswith("data centers") and nd and not dc) or (k.startswith("not data centers") and dc and not nd)
    if odd:
        n += 1
        print(f"W{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} kind=<{k[:60]}>")
        print("   " + re.sub(r"\s+", " ", w))
print("rows", n)
