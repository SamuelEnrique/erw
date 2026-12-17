"""Chain 940 (session 26023), after eye read 92 (C940-283, D52): figures dropped as "not load: peak" or "a peak, not large
load", with the words around them, and whether the same figure is a row of the same document. Reads runs/c925/extract and
the table; writes nothing.
    python -I runs/c940/peak_drop_scan.py TABLE.csv > runs/c940/probe_ns/peak_drop_scan.out
"""
import csv, glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_peak", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
rows = set()
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    rows.add((r["source_url"], r["mw"]))
seen = set()
n = 0
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        s = rec["sentence"]
        for sk in skipped:
            why = sk.get("why", "") if isinstance(sk, dict) else str(sk)
            if "peak" not in why:
                continue
            fig = sk.get("figure", "") if isinstance(sk, dict) else ""
            key = (rec["doc_url"], fig, why)
            if key in seen:
                continue
            seen.add(key)
            i = s.find(fig)
            mw = None
            m = re.match(r"([\d.,]+|one|two|nine)\s*(\w+)", fig)
            n += 1
            print(f"P{n} {rec['slug']} {rec['filed']} {fig} | {why}")
            print("   ...", s[max(0, i - 160):i + len(fig) + 110].replace("\n", " "))
print("peak drops:", n)
