"""Chain 940 (session 26023): print an eye-read draw's kept rows with the words around the figure (220 characters).
    python -I runs/c940/eye_print.py TABLE_DIR EYE_DIR       reads EYE_DIR/kept_60_sample.csv. No request, no model."""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, eye = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec)
rows = {r["event_id"]: r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))}
for k in csv.DictReader(open(os.path.join(eye, "kept_60_sample.csv"), encoding="utf-8")):
    r = rows[k["event_id"]]; rec = sent.get(r["x_sentence_sha1"], {})
    s = re.sub(r"\s+", " ", rec.get("sentence", "")); v = r["x_value_as_written"]
    j = s.find(v); j = j if j >= 0 else 0
    print(f"K{k['n']} {r['x_slug']} {r['event_date']} {r['x_form']} mw={r['mw']} [{r['status']}|{r['x_stage_words']}|{r['x_stage_basis']}] state={r['x_state']} kind={r['x_load_kind'][:40]} whose={r['x_whose'][:40]} util={r['parties'][:40]}")
    if r["x_stage_basis"] == "the sentence before":
        print("   CTX:", re.sub(r"\s+", " ", rec.get("context") or "")[-160:])
    print("   W:", s[max(0, j - 200):j + 140])
