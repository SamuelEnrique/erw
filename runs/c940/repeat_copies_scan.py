"""Chain 940 (session 26023), after mend 130 (C940-280): where one document gives the same figure in more than one
sentence, read each sentence alone and list the copies whose class or kind differ, beside the copy the table kept.
Reads runs/c925/extract and the table; writes nothing.
    python -I runs/c940/repeat_copies_scan.py TABLE.csv > runs/c940/probe_ns/repeat_copies_scan.out
"""
import collections, csv, importlib.util, json, glob, os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_rep", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
kept = collections.defaultdict(list)
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if r["x_reader"].endswith("large_load_rows.py"):
        kept[(r["source_url"], r["mw"])].append(r)
copies = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        try:
            out, _ = R.rows_of(rec, OPS, UL, PAR)
        except Exception as e:  # a sentence the reader cannot read alone is counted, not hidden
            print("ERROR", rec.get("slug"), rec.get("filed"), type(e).__name__, str(e)[:80])
            continue
        for r in out:
            copies[(r["source_url"], r["mw"])].append((r["status"], r["x_load_kind"].split(";")[0][:30], r["x_measure_words"][:50], r["x_stage_words"]))
n = 0
for k, cs in copies.items():
    if len(cs) < 2 or k not in kept:
        continue
    if len({(c[0], c[1]) for c in cs}) > 1:
        n += 1
        kr = kept[k][0]
        print(f"{k[0].rsplit('/', 1)[-1][:40]} {k[1]} MW | kept: {kr['status']} / {kr['x_load_kind'].split(';')[0][:30]} / {kr['x_measure_words'][:40]}")
        for c in cs:
            print(f"     copy: {c[0]} / {c[1]} / {c[2]} [{c[3]}]")
print("figures with copies that differ in class or kind:", n)
