"""Chain 940 (session 26023), after mend 131 (C940-285): figures dropped for a not-load word that stands before the figure
with a footnote marker ("(7) ") between them, where the words from that bullet to the figure name load. Reads runs/c925/extract and the
table; writes nothing.
    python -I runs/c940/notload_before_footnote_scan.py TABLE_DIR > runs/c940/probe_ns/notload_before_footnote_scan.out
"""
import csv, glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_nlf", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
seen, n = set(), 0
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        s = rec["sentence"]
        for sk in skipped:
            why, fig = sk["why"], sk["figure"]
            if not why.startswith("not load: "):
                continue
            word = why[len("not load: "):]
            i = s.find(fig)
            before = s[max(0, i - 160):i]
            w = before.lower().rfind(word.lower())
            if w < 0:
                continue
            bms = list(re.finditer(r"\(\d{1,2}\)\s+(?=[A-Z])", before[w:]))
            if not bms:
                continue
            seg = before[w:][bms[-1].end():]
            if not R.LOAD.search(seg) or R.NOT_LOAD.search(seg):
                continue
            key = (rec["doc_url"], fig)
            if key in seen:
                continue
            seen.add(key)
            n += 1
            print(f"B{n} {rec['slug']} {rec['filed']} {fig} | {why}")
            print("   ...", s[max(0, i - 200):i + len(fig) + 100].replace("\n", " "))
print("drops for a not-load word across a footnote marker before the figure:", n)
