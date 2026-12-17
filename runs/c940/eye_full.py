"""Chain 940 (session 26023): print the whole sentence, around the figure, for kept rows of an eye-read draw.
    python -I runs/c940/eye_full.py TABLE_DIR EYE_DIR K [K ...]   (K is the draw's number, 6 or K6)
No request, no model."""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, eye, ks = sys.argv[1], sys.argv[2], [int(k.lstrip("K")) for k in sys.argv[3:]]
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
rows = {r["event_id"]: r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))}
kept = {int(r["n"]): r for r in csv.DictReader(open(os.path.join(eye, "kept_60.csv"), encoding="utf-8"))}
for k in ks:
    r = rows[kept[k]["event_id"]]
    s = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], ""))
    j = s.find(r["x_value_as_written"] + " " + r["x_unit_as_written"])
    j = j if j >= 0 else s.find(r["x_value_as_written"])
    print(f"K{k} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} | ...{s[max(0, j - 700):j + 500]}...\n")
