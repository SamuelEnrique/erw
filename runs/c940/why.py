"""Chain 940: for rows of a table (by slug and MW), print the figure's segments as the reader saw them. Debug only."""
import csv, glob, hashlib, importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__)); C925 = os.path.join(HERE, "..", "c925"); sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("r", os.path.join(C925, "large_load_rows.py")); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
sent = {}
for f in glob.glob(os.path.join(C925, "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        r = json.loads(ln); sent.setdefault(hashlib.sha1(r["sentence"].encode()).hexdigest(), r)
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#"))]
want = sys.argv[2:]
for r in rows:
    if r["event_id"] in want or f'{r["x_slug"]}:{r["event_date"]}:{r["mw"]}' in want:
        s = sent[r["x_sentence_sha1"]]["sentence"]
        figs = list(R.FIG.finditer(s))
        for i, m in enumerate(figs):
            if m.group(1) == r["x_value_as_written"]:
                b, a = R.segments(s, figs, i)
                print(r["x_slug"], r["event_date"], r["mw"], r["status"], "| words:", R.measure_words(b, a))
                print("   BEFORE:", b[-160:]); print("   AFTER :", a[:160]); print()
