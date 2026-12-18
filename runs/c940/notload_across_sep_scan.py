"""Chain 940 (session 26023), after eye read 93 (D32): figures dropped for a not-load word that stands before the figure
with a bullet or a footnote marker ("(7) ") between them, where the words from that mark to 60 characters after the figure
name load and no resource. Each is marked kept (the figure is a row of the same document) or LOST. Reads runs/c925/extract
and the table; writes nothing.
    python -I runs/c940/notload_across_sep_scan.py TABLE_DIR > runs/c940/probe_ns/notload_across_sep_scan.out
"""
import csv, glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_nls", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
SEP = re.compile(R.BULLET.pattern + r"|\(\d{1,2}\)\s+(?=[A-Z~])")
UNIT = {"mw": 1, "mws": 1, "megawatt": 1, "megawatts": 1, "gw": 1000, "gws": 1000, "gigawatt": 1000, "gigawatts": 1000}
def mw_of(fig):
    m = re.match(r"([\d.,]+)\+?\s*([A-Za-z]+)", fig)
    try:
        return str(round(float(m.group(1).replace(",", "")) * UNIT.get(m.group(2).lower(), 0)))
    except (AttributeError, ValueError):
        return None
rows = set()
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["mw"]:
        rows.add((r["source_url"], str(round(float(r["mw"])))))
seen, n, lost = set(), 0, 0
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        s = rec["sentence"]
        for sk in skipped:
            why, fig = sk["why"], sk["figure"]
            for part in why.split("; "):
                if part.startswith("not load: "):
                    word = part[len("not load: "):]
                    break
            else:
                continue
            for m in re.finditer(re.escape(fig), s):
                i = m.start()
                before = s[max(0, i - 160):i]
                w = before.lower().rfind(word.lower())
                if w < 0:
                    continue
                seps = list(SEP.finditer(before, w))
                if not seps:
                    continue
                seg = before[seps[-1].end():] + " " + s[i + len(fig):i + len(fig) + 60]
                if not R.LOAD.search(seg) or R.NOT_LOAD.search(seg):
                    continue
                key = (rec["doc_url"], fig)
                if key in seen:
                    break
                seen.add(key)
                n += 1
                kept = (rec["doc_url"], mw_of(fig)) in rows
                lost += not kept
                print(f"S{n} {'kept' if kept else 'LOST'} {rec['slug']} {rec['filed']} {fig} | {why}")
                print("   ...", s[max(0, i - 200):i + len(fig) + 100].replace("\n", " "))
                break
print("drops across a bullet or footnote marker:", n, "of which not a row of the document:", lost)
