"""Chain 940 (session 26023, C940-306): rows of the generic reader whose figure, as written in its sentence, stands next to
a word of comparison ("vs.", "versus", "compared to/with", "up from", "from ... to", "increase(d) from", "since ..."),
to find an earlier value a filing compares with that was taken as a row. Prints each with 90 characters either side.
    python -I runs/c940/compare_scan.py TABLE_DIR > runs/c940/probe_ns/compare_scan.out
No request, no model, writes nothing."""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for l in open(f, encoding="utf-8"):
        d = json.loads(l)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))
        if r["x_reader"].startswith("runs/c925/large_load_rows.py") and r["mw"]]
BEFORE = re.compile(r"(\bvs\.?|\bversus|compared (?:to|with)|up from|\bfrom( approximately| about| over| nearly| ~)?|increased? from|since [A-Z][a-z]+\.? \d{4} \(?)\s*[~>≈]?\s*$", re.I)
AFTER = re.compile(r"^\s*(?:GW|GWs|gigawatts?|MW|MWs|megawatts?)?\s*\)?\s*(?:to|vs\.?|versus|compared|in (?:Q[1-4] )?20\d\d|at (?:\d+/\d+/\d+|year[- ]end))\b", re.I)
n = 0
for r in rows:
    s = sent.get(r["x_sentence_sha1"], "")
    v = re.escape(r["x_value_as_written"])
    for m in re.finditer(r"(?<![\d.,])" + v + r"(?![\d])", s):
        b, a = s[max(0, m.start() - 40):m.start()], s[m.end():m.end() + 40]
        if BEFORE.search(b) or (re.match(r"^\s*(?:\+\s*)?(?:GW|GWs|gigawatts?|MW|MWs|megawatts?)?\s*to\s+[~>]?\s*\d", a, re.I)):
            n += 1
            print(f"{r['event_id']} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} | ...{s[max(0, m.start() - 90):m.end() + 90]}...")
            break
print("rows:", len(rows), "with a word of comparison beside the figure:", n)
