"""Chain 940 (session 26023): rows of the generic reader with service-date words that do not stand within 100 characters
of the figure in its sentence (each occurrence of the figure tried). Prints each with the words between. No request, no model.
    python -I runs/c940/date_window.py TABLE_DIR"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
t = sys.argv[1]
S = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        S.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
n = m = 0
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if not r["x_reader"].startswith("runs/c925/large_load_rows.py") or not r["x_sentence_sha1"] or not r["x_service_date_words"]:
        continue
    m += 1
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"] + " " + r["x_unit_as_written"]
    d = r["x_service_date_words"]
    pos = [x.start() for x in re.finditer(re.escape(v), s)] or [x.start() for x in re.finditer(re.escape(r["x_value_as_written"]), s)]
    dp = [x.start() for x in re.finditer(re.escape(d), s)]
    if not pos or not dp:
        continue
    dist = min(abs(a - b) for a in pos for b in dp)
    if dist > 100:
        n += 1
        a, b = min(((a, b) for a in pos for b in dp), key=lambda p: abs(p[0] - p[1]))
        lo, hi = min(a, b), max(a, b)
        print(f"D{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} date=<{d}> year={r['x_service_year']} dist={dist}")
        print("   " + re.sub(r"\s+", " ", s[max(0, lo - 40): hi + len(d) + 20])[:420])
print("rows with date words", m, "far", n)
