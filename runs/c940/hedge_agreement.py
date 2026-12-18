"""Chain 940 (session 26023): rows read "under agreement" or "in service" whose 80 characters either side of the figure
hold a hedge or a negation (not yet, without, pending, potential, prospective, may, could, if, subject to, expected
to sign, negotiat-). Each is printed with its window. No request, no model.
    python -I runs/c940/hedge_agreement.py TABLE_DIR"""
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
H = re.compile(r"\bnot yet\b|\bwithout\b|\bpending\b|\bpotential\b|\bprospective\b|\bmay\b|\bcould\b|\bif\b|\bsubject to\b|"
               r"\bexpect(?:s|ed)? to (?:sign|execute|contract|finalize)|\bnegotiat\w*|\bnon-binding\b|\bletters? of intent\b|\bLOI\b", re.I)
n = 0
seen = set()
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if r["status"] not in ("under agreement", "in service") or not r["x_sentence_sha1"]:
        continue
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"(?!\d)\s*" + re.escape(r["x_unit_as_written"][:2]), s)
    if not m:
        continue
    w = s[max(0, m.start() - 80):m.end() + 80]
    h = H.search(w)
    if h:
        k = (r["x_slug"], r["mw"], w)
        if k in seen:
            continue
        seen.add(k)
        n += 1
        print(f"H{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} [{r['x_stage_words']}] hedge=[{h.group(0)}] <{re.sub(r'\s+', ' ', w)}>")
print("rows", n)
