"""Chain 940 (session 26023): rows whose state is "named in the sentence" where no name of that state lies in the figure's
own bullet (between the bullet marks around it), so the state comes from another bullet. Reads a built table and the
extract; writes nothing."""
import csv, sys, json, hashlib, re, os
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import large_load_rows as R
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1] + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
want = [r for r in rows if r["x_state_basis"] == "named in the sentence"]
names = {}
for nm, code in R.STATES.items():
    names.setdefault(code, []).append(nm)
names.setdefault("WA", []).append("Washington")
sent = {}
for slug in {r["x_slug"] for r in want}:
    for ln in open(os.path.join(HERE, "..", "c925", "extract", slug + ".jsonl"), encoding="utf-8"):
        d = json.loads(ln)
        sent[hashlib.sha1(d["sentence"].encode()).hexdigest()] = d["sentence"]
mark = re.compile("[\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023]")
n = 0
for r in want:
    s = sent.get(r["x_sentence_sha1"], "")
    if not s or not mark.search(s):
        continue
    v = r["x_value_as_written"]
    m = re.search(re.escape(v) + r"\s*\+?\s*" + re.escape(r["x_unit_as_written"][:2]), s)
    if not m:
        continue
    pos = m.start()
    marks = [x.start() for x in mark.finditer(s)]
    lo = max([0] + [x for x in marks if x <= pos])
    hi = min([len(s)] + [x for x in marks if x > pos])
    own = s[lo:hi]
    if not any(re.search(r"\b" + nm + r"\b", own) for nm in names.get(r["x_state"], [])):
        n += 1
        w = re.sub(r"\s+", " ", s[max(0, pos - 250):pos + 100])
        print(f"{r['x_slug']} {r['event_date']} {r['mw']} {r['status']} st={r['x_state']} | {w}\n")
print("rows", n, "of", len(want))
