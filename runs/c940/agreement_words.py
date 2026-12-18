"""Chain 940 (session 26023): rows read asked, in study or not stated whose 60 characters either side of the figure hold an agreement word (signed, executed, contracted, an agreement or ESA)
    python -I runs/c940/agreement_words.py TABLE_DIR"""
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
H = re.compile(r"\bsigned\b|\bexecuted\b|\bcontracted\b|\bcontracts?\b|\bagreements?\b|\bESAs?\b|\bcommitted\b", re.I)
n = 0
seen = set()
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if r["status"] not in ("asked", "in study", "not stated") or not r["x_sentence_sha1"]:
        continue
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"(?!\d)\s*" + re.escape(r["x_unit_as_written"][:2]), s)
    if not m:
        continue
    w = s[max(0, m.start() - 60):m.end() + 60]
    h = H.search(w)
    if h:
        k = (r["x_slug"], r["mw"], w)
        if k in seen:
            continue
        seen.add(k)
        n += 1
        print(f"H{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} [{r['x_stage_words']}] hedge=[{h.group(0)}] <{re.sub(r'\s+', ' ', w)}>")
print("rows", n)
