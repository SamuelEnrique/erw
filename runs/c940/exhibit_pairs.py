"""Chain 940 (session 26023): figures given with the same MW, stage and company by two or more documents of one filing
(a release and its slides, both exhibits of one 8-K), each a row by the method's rule. Reads only.
    python -I runs/c940/exhibit_pairs.py TABLE_DIR"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
g = collections.defaultdict(list)
for r in csv.DictReader(ln for ln in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if r["mw"]:
        g[(r["x_accession"], r["mw"], r["status"], r["parties"])].append(r)
keys = {k: rs for k, rs in g.items() if len({r["source_url"] for r in rs}) > 1}
print(len(keys), "figures in more than one document of one filing;", sum(len(rs) for rs in keys.values()), "rows;",
      len({k[0] for k in keys}), "filings;", dict(collections.Counter(rs[0]["x_slug"] for rs in keys.values())))
for (acc, mw, st, co), rs in sorted(keys.items(), key=lambda kv: (kv[1][0]["x_slug"], kv[1][0]["event_date"])):
    print(f"  {rs[0]['x_slug']} {rs[0]['event_date']} {mw} {st} {co}: " + ", ".join(sorted(r["source_url"].rsplit("/", 1)[1] for r in rs)))
