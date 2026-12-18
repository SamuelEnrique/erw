"""Chain 940 (session 26023): how many kept rows are the same figure as another kept row of the same document, one with a
state and one without (same URL, MW, stage, date words, period, reader). Reads a built table; writes nothing."""
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1] + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
g = collections.defaultdict(list)
for r in rows:
    if r["status"] == "none named" or not r["mw"]:
        continue
    g[(r["source_url"], r["mw"], r["status"], r["x_service_date_words"], r.get("x_period", ""), r["x_reader"][:40])].append(r)
n = 0
for k, v in g.items():
    sts = {r["x_state"] for r in v}
    if "" in sts and len(sts) > 1:
        n += 1
        for r in v:
            print(r["x_slug"], r["event_date"], r["mw"], r["status"], "st=" + r["x_state"], "|", r["x_state_basis"][:45], "|", r["x_measure_words"][:70], "|", r["x_load_kind"][:30])
        print()
print("groups", n)
