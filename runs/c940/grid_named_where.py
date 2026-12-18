"""Chain 940 (session 26023): rows whose grid basis is "named in the sentence": is the ISO named in the sentence itself,
or only in the text read before it (the reader searches both)? Lists the second kind, with the words naming it. Reads the
table and runs/c925/extract; writes nothing.
    python -I runs/c940/grid_named_where.py TABLE_DIR > runs/c940/probe_ns/grid_named_where.out
"""
import csv, glob, hashlib, json, os, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
ISO = {"PJM": r"\bPJM\b", "ERCOT": r"\bERCOT\b", "MISO": r"\bMISO\b", "SWPP": r"\bSPP\b|Southwest Power Pool",
       "CISO": r"\bCAISO\b|California ISO", "NYIS": r"\bNYISO\b", "ISNE": r"ISO[- ]NE\b|ISO New England"}
rec = {}
for f in glob.glob(os.path.join(here, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        rec.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d)
c = Counter()
n = 0
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if r["x_grid_basis"] != "named in the sentence":
        continue
    d = rec.get(r["x_sentence_sha1"], {})
    s, ctx = d.get("sentence", ""), d.get("context") or ""
    p = ISO.get(r["x_grid"], r"$^")
    where = "sentence" if re.search(p, s) else ("text before" if re.search(p, ctx) else "neither")
    c[(r["x_slug"], where)] += 1
    if where != "sentence":
        n += 1
        m = re.search(p, ctx)
        print(f"G{n} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} {r['mw']} {r['x_grid']} ({where}) | ...{ctx[max(0, m.start() - 90):m.end() + 60] if m else ''}")
print("by parent and where:", dict(sorted(c.items())))
