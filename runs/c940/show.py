"""Chain 940: print the whole sentence of rows by event_id (for the eye read). python -I show.py TABLE id [id...]"""
import csv, glob, hashlib, json, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        r = json.loads(ln); sent.setdefault(hashlib.sha1(r["sentence"].encode()).hexdigest(), r)
rows = {r["event_id"]: r for r in csv.DictReader(ln for ln in open(sys.argv[1], encoding="utf-8") if not ln.startswith("#"))}
for a in sys.argv[2:]:
    if a in rows:
        r = rows[a]; s = sent.get(r["x_sentence_sha1"], {})
        print(a, r["mw"], r["x_value_as_written"], r["status"], r["x_stage_words"], "|", r["x_measure_words"]); print("  ", s.get("sentence")); print()
    else:
        s = sent.get(a); print(a, s["slug"], s["filed"]); print("  CTX", s.get("context")); print("  ", s["sentence"]); print()
