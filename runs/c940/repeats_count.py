"""Chain 940 (session 26023): the repeats the method note states, counted on a table. Within one document (source_url),
rows with the same company (parties), stage (status) and MW are a figure restated; the generic reader's are split by
what differs (service date words, state, both, neither: another sentence), chain 900's readers' are counted apart.
    python -I runs/c940/repeats_count.py TABLE_DIR
No request, no model."""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")) if r["mw"]]
print("figures", len(rows))
g = collections.defaultdict(list)
for r in rows:
    g[(r["source_url"], r["parties"], r["status"], r["mw"], r["x_reader"].startswith("runs/c925/large_load_rows.py"))].append(r)
gen, c900 = collections.Counter(), 0
for k, rs in g.items():
    if len(rs) < 2:
        continue
    if not k[4]:
        c900 += len(rs) - 1
        continue
    dd = len({r["x_service_date_words"] for r in rs}) > 1
    ds = len({r["x_state"] for r in rs}) > 1
    why = "both" if dd and ds else "service date" if dd else "state" if ds else "neither (another period or grid)"
    gen[why] += len(rs) - 1
print("generic reader, extra rows by what differs:", dict(gen), "total", sum(gen.values()))
print("chain 900's readers, extra rows (another year, measure or quarter of a slide):", c900)
