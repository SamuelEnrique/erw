"""Chain 940 (session 26023): the extract's sentences that give no row of the generic reader, and how many some eye read
drew (any runs/c940/eye*/dropped_60*.csv); each never drawn is printed with the reader's reasons. Writes nothing.
    python -I runs/c940/dropped_coverage.py TABLE_DIR > runs/c940/probe_ns/dropped_coverage.out
"""
import csv, glob, hashlib, importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("rows_dc", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
sent = {}
for f in glob.glob(os.path.join(C925, "extract", "*.jsonl")):
    for l in open(f, encoding="utf-8"):
        d = json.loads(l)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d)
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
used = {r["x_sentence_sha1"] for r in rows if r["x_reader"].startswith("runs/c925/large_load_rows.py")}
seen = set()
for p in glob.glob(os.path.join(HERE, "eye*", "dropped_60*.csv")):
    seen |= {r["sha1"] for r in csv.DictReader(open(p, encoding="utf-8")) if "sha1" in r}
pool = {h for h in sent if h not in used}
print("extract sentences:", len(sent), "giving no row of the generic reader:", len(pool), "drawn by an eye read:", len(pool & seen), "never drawn:", len(pool - seen))
for h in sorted(pool - seen):
    d = sent[h]
    out, sk = R.rows_of(d, OPS, UL, PAR)
    print(h, d["slug"], d["filed"], d["form"], [(s["figure"], s["why"]) for s in sk])
    print("   S:", d["sentence"][:400])
