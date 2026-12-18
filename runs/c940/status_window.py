"""Chain 940 (session 26023): rows of the generic reader with a stage whose own window, 60 characters either side of
the figure in its sentence, holds the stage words of exactly one other stage (by the reader's own STAGES patterns) and
none of its own. A row whose stage came from beyond the window is where the reader reached further than the figure's
own words. Prints each with its window. No request, no model.
    python -I runs/c940/status_window.py TABLE_DIR"""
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
    if not r["x_reader"].startswith("runs/c925/large_load_rows.py") or not r["x_sentence_sha1"] or r["status"] in ("not stated", "none named"):
        continue
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"] + " " + r["x_unit_as_written"]
    i = s.find(v)
    if i < 0:
        continue
    w = s[max(0, i - 60): i + len(v) + 60]
    found = {c for c, p in R.STAGES if p.search(w)}
    if found and r["status"] not in found and len(found) == 1:
        n += 1
        print(f"S{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} [{r['x_stage_words'][:30]}]({r['x_stage_basis']}) window has {sorted(found)}")
        print("   " + re.sub(r"\s+", " ", w))
print("rows", n)
