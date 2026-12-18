"""Chain 940 (session 26023), after eye read 94 (K53, WEC's "Oracle 1,300 MW"): rows whose kind is large load with data
centers not named, where the 120 characters about the figure in its sentence name a company that builds or runs data
centers. Reads the table and runs/c925/extract; writes nothing.
    python -I runs/c940/dc_company_kind_scan.py TABLE_DIR > runs/c940/probe_ns/dc_company_kind_scan.out
"""
import collections, csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
DC = re.compile(r"\b(?:Microsoft|Oracle|Google|Alphabet|Meta|Amazon|AWS|OpenAI|QTS|Vantage|Switch|CyrusOne|Applied Digital|"
                r"Digital Realty|Equinix|Sabey|Aligned|Stack Infrastructure|Compass|EdgeCore|Tract|CoreWeave|Crusoe|Stargate|"
                r"hyperscal\w*)\b")
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
n, by = 0, collections.Counter()
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if not r["x_load_kind"].startswith("large load; data centers not named"):
        continue
    t = sent.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"\s*\+?\s*(?:MW|GW|megawatt|gigawatt)", t, re.I) if v else None
    i = m.start() if m else -1
    win = t[max(0, i - 120):i + 120] if i >= 0 else ""
    hits = sorted(set(DC.findall(win)))
    if not hits:
        continue
    n += 1
    by[r["x_slug"]] += 1
    print(f"C{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} | {', '.join(hits)} | {r['x_load_kind'][:60]}")
    print("   ...", win.replace("\n", " "))
print("rows:", n, dict(by))
