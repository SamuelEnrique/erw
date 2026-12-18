"""Chain 940 (session 26023), after C940-292: figures dropped for any reason that no document of the same company and
filing day keeps as a row, where a load word and a stage word stand in the 60 characters before the figure and no
resource word in the 60 characters either side. Reads runs/c925/extract and the table; writes nothing.
    python -I runs/c940/anydrop_near_scan.py TABLE_DIR > runs/c940/probe_ns/anydrop_near_scan.out
"""
import csv, glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_any", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
UNIT = {"mw": 1, "mws": 1, "megawatt": 1, "megawatts": 1, "gw": 1000, "gws": 1000, "gigawatt": 1000, "gigawatts": 1000}
WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
def mw_of(fig):
    m = re.match(r"~?([\d.,]+|[a-z]+)\+?\s*([A-Za-z]+)", fig)
    if not m:
        return None
    v = WORDS.get(m.group(1).lower(), m.group(1))
    try:
        return str(round(float(v.replace(",", "")) * UNIT.get(m.group(2).lower(), 0)))
    except ValueError:
        return None
rows = set()
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["mw"]:
        rows.add((r["x_slug"], r["event_date"], str(round(float(r["mw"])))))
seen, n = set(), 0
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        s = rec["sentence"]
        for sk in skipped:
            fig = sk["figure"]
            if (rec["slug"], rec["filed"], mw_of(fig)) in rows:
                continue
            i = s.find(fig)
            before = s[max(0, i - 60):i]
            if not R.LOAD.search(before) or not any(p.search(before) for _, p in R.STAGES):
                continue
            if R.NOT_LOAD.search(before + " " + s[i:i + len(fig) + 60]):
                continue
            key = (rec["slug"], rec["filed"], fig)
            if key in seen:
                continue
            seen.add(key)
            n += 1
            print(f"A{n} {rec['slug']} {rec['filed']} {fig} | {sk['why']} | {rec['doc_url'].rsplit('/', 1)[-1]}")
            print("   ...", s[max(0, i - 220):i + len(fig) + 80].replace("\n", " "))
print("dropped for any reason, not a row that day, load and stage words within 60 characters before, no resource word near:", n)
