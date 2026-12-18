"""Chain 940 (session 26023): a targeted read of the figures the reader left out as "no load word beside the figure"
whose sentence speaks of data centers, hyperscalers or large load within 100 characters, and whose value the same
document gives in no kept row. Prints them for reading by eye; writes runs/c940/noloadword_scan.csv. No request, no model.
    python -I runs/c940/noloadword_scan.py runs/c940/table17
"""
import csv, glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("r", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
tdir = sys.argv[1]
kept = {}
for r in csv.DictReader(l for l in open(os.path.join(tdir, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    kept.setdefault(r["source_url"], set()).add(r["mw"])
NEAR = re.compile(r"data[- ]cent|hyperscal|large[- ]load|\bAI\b", re.I)
out = []
for fn in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    for ln in open(fn, encoding="utf-8"):
        rec = json.loads(ln)
        try:
            rows, skipped = R.rows_of(rec, OPS, UL, PAR)
        except Exception as e:  # noqa: BLE001
            continue
        s = rec["sentence"]
        for sk in skipped:
            if sk["why"] != "no load word beside the figure":
                continue
            i = s.find(sk["figure"])
            if i < 0 or not NEAR.search(s[max(0, i - 100):i + len(sk["figure"]) + 100]):
                continue
            mw = re.sub(r"[^\d.]", "", sk["figure"].split()[0])
            try:
                v = float(mw) * (1000 if re.search(r"G[Ww]|gigawatt", sk["figure"]) else 1)
            except ValueError:
                continue
            url = rec.get("doc_url") or rec.get("url", "")
            if str(int(v)) in kept.get(url, set()):
                continue
            out.append((rec["slug"] if "slug" in rec else os.path.basename(fn)[:-6], rec["filed"], url, sk["figure"], s[max(0, i - 160):i + len(sk["figure"]) + 90]))
w = csv.writer(open(os.path.join(HERE, "noloadword_scan.csv"), "w", newline="", encoding="utf-8"), lineterminator="\n")
w.writerow(["n", "slug", "filed", "doc_url", "figure", "window", "verdict", "note"])
for n, o in enumerate(out, 1):
    w.writerow([n, *o, "", ""])
    print(n, o[0], o[1], o[3], "|", re.sub(r"\s+", " ", o[4]))
print(len(out), "figures", file=sys.stderr)
