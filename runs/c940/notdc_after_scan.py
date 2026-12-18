"""Chain 940 (session 26023), after eye read 116 K33 (CMS's "New & Expanding Load YTD 2022 ~200 MW >80 agreements Gotion
Global EV Battery Manufacturer", read not data centers from the next entry's label): every row whose kind is "not data
centers" read from the words after it, with the words between the figure and the label, and its settled verdict.
Reads the table, runs/c925/extract and docs/state/c940/settled_verdicts.csv; writes nothing.
    python -I runs/c940/notdc_after_scan.py TABLE_DIR > runs/c940/probe_ns/notdc_after_scan.out
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
S = {r["event_id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "..", "docs", "state", "c940", "settled_verdicts.csv"), encoding="utf-8"))}
sent = {}
for f in glob.glob(os.path.join(here, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
n = 0
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if not r["x_load_kind"].startswith("not data centers (the words after it"):
        continue
    t = sent.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    m = re.search(r"(?<![\d.,])" + re.escape(v) + r"\s*\+?\s*(?:MW|GW|megawatt|gigawatt)s?", t, re.I) if v else None
    i, j = (m.start(), m.end()) if m else (0, 0)
    n += 1
    s = S.get(r["event_id"], {})
    print(f"N{n} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} | {r['x_load_kind']} | {s.get('verdict', '-')} {s.get('eye_reads', '')}")
    print(f"   {t[max(0, i - 120):i]}[[{t[i:j]}]]{t[j:j + 140]}")
print(f"rows: {n}")
