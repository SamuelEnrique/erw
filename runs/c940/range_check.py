"""Chain 940 (session 26023): rows whose qualifier says "range from N (the upper figure taken)": the low end N against
the figure as written, and the words of the range in the sentence. Reads the table and runs/c925/extract; writes nothing.
    python -I runs/c940/range_check.py TABLE_DIR > runs/c940/probe_ns/range_check.out
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(here, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
n = bad = 0
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    m = re.search(r"range from ([\d.,]+)", r["x_qualifier"])
    if not m:
        continue
    n += 1
    lo, hi = float(m.group(1).replace(",", "")), float(r["x_value_as_written"].replace(",", ""))
    t = sent.get(r["x_sentence_sha1"], "")
    f = re.search(r"(?<![\d.,])" + re.escape(r["x_value_as_written"]) + r"\s*\+?\s*(?:MW|GW|megawatt|gigawatt)", t, re.I)
    ctx = t[max(0, f.start() - 60):f.end()] if f else "(figure not found)"
    flag = "" if lo < hi else "  <-- low not below top"
    bad += lo >= hi
    print(f"R{n} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} {lo:g}..{hi:g} {r['x_unit_as_written']} | ...{ctx}{flag}")
print(f"ranged rows: {n}; low end not below the top: {bad}")
