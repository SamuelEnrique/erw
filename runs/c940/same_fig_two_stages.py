"""Chain 940 (session 26023): kept rows of one document with the same MW but different stages (status), side by side,
to read whether one figure was given two stages. Reads a built table; writes nothing."""
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1] + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
g = collections.defaultdict(list)
for r in rows:
    if r["status"] != "none named" and r["mw"]:
        g[(r["source_url"], r["mw"])].append(r)
n = 0
for k, v in sorted(g.items(), key=lambda kv: (kv[1][0]["x_slug"], kv[1][0]["event_date"])):
    if len({r["status"] for r in v}) > 1:
        n += 1
        for r in v:
            print(f"{r['x_slug']} {r['event_date']} {r['mw']} {r['status']:16} st={r['x_state']:3} | stage=[{r['x_stage_words'][:30]}]({r['x_stage_basis'][:20]}) | {r['x_measure_words'][:80]}")
        print()
print("groups", n)
