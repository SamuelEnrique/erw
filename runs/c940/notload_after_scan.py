"""Chain 940 (session 26023), after C940-284: figures dropped for a not-load word ("not load: ...") whose 70 characters
before name load and a stage, and that are not a row of the same document. Reads runs/c925/extract and the table; writes
nothing.
    python -I runs/c940/notload_after_scan.py TABLE.csv > runs/c940/probe_ns/notload_after_scan.out
"""
import csv, glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_nla", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
UNIT = {"mw": 1, "megawatt": 1, "megawatts": 1, "mws": 1, "gw": 1000, "gws": 1000, "gigawatt": 1000, "gigawatts": 1000}
def mw_of(fig):
    m = re.match(r"([\d.,]+)\s*([A-Za-z]+)", fig)
    if not m:
        return None
    try:
        return str(round(float(m.group(1).replace(",", "")) * UNIT.get(m.group(2).lower(), 0)))
    except ValueError:
        return None
rows = set()
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if r["mw"]:
        rows.add((r["source_url"], str(round(float(r["mw"])))))
seen, n = set(), 0
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        s = rec["sentence"]
        for sk in skipped:
            why, fig = sk["why"], sk["figure"]
            if not why.startswith("not load:"):
                continue
            key = (rec["doc_url"], fig)
            if key in seen or (rec["doc_url"], mw_of(fig)) in rows:
                continue
            i = s.find(fig)
            before = s[max(0, i - 70):i]
            if R.NOT_LOAD.search(before) or not R.LOAD.search(before):
                continue
            if not any(p.search(before) for _, p in R.STAGES):
                continue
            seen.add(key)
            n += 1
            print(f"N{n} {rec['slug']} {rec['filed']} {fig} | {why}")
            print("   ...", s[max(0, i - 160):i + len(fig) + 120].replace("\n", " "))
print("drops with load and a stage before, a not-load word after, and no row of the document:", n)
