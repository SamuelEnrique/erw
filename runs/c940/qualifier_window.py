"""Chain 940 (session 26023): the generic reader's rows whose qualifier is empty, while the 30 characters before the
figure in its sentence hold a qualifier word or a range ("1 - 2 GW", "3 to 5 GW"). Each is printed with its window.
No request, no model.
    python -I runs/c940/qualifier_window.py TABLE_DIR"""
import csv, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
X = "C:/Users/Shared/Documents/erw-c940/runs/c925/extract"
S = {}
for fn in os.listdir(X):
    if fn.endswith(".jsonl"):
        for ln in open(os.path.join(X, fn), encoding="utf-8"):
            s = json.loads(ln)["sentence"]
            S[hashlib.sha1(s.encode("utf-8")).hexdigest()] = s
Q = re.compile(r"(?:approximately|approx\.?|about|over|more than|greater than|in excess of|up to|nearly|almost|at least|roughly|some|around|~|\+|>|exceed\w*)\s*$", re.I)
RNG = re.compile(r"\d[\d,.]*\s*(?:MW|GW)?s?\s*(?:-|\u2013|to)\s*$", re.I)
n = 0
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if not r["mw"] or not r["x_sentence_sha1"] or r["x_qualifier"]:
        continue
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    for m in re.finditer(r"(?<![\d.,])" + re.escape(v) + r"(?![\d])\s*" + re.escape(r["x_unit_as_written"][:2]), s):
        w = s[max(0, m.start() - 30):m.start()]
        if Q.search(w) or RNG.search(w):
            n += 1
            print(f"Q{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} <{w}{s[m.start():m.end() + 25]}>")
            break
print("rows", n)
