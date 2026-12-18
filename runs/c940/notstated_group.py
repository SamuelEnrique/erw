"""Chain 940 (session 26023): the "not stated" rows grouped by company, MW and measure words, as notstated_72.out was
(C940-106), each group with its first row's words around the figure. Reads only.
    python -I runs/c940/notstated_group.py TABLE_DIR"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sent = {}
for f in glob.glob("runs/c925/extract/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
g = {}
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")) if r["status"] == "not stated"]
for r in rows:
    g.setdefault((r["x_slug"], r["mw"], r["x_measure_words"][:45]), []).append(r)
print(len(rows), "rows", len(g), "groups")
for (slug, mw, mwds), rs in sorted(g.items()):
    ds = sorted(r["event_date"] for r in rs)
    r = rs[0]; s = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], "")); v = r["x_value_as_written"]; j = max(s.find(v), 0)
    print(f"{slug} {mw} <{mwds}> x{len(rs)} {ds[0]}..{ds[-1]} kind={r['x_load_kind'][:30]} whose={r['x_whose'][:25]}")
    print("   W:", s[max(0, j - 160):j + 110] if s else "(chain 900's reader) " + r["x_reader"][:50])
