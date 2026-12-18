"""Chain 940 (session 26023): the same figure of one company, said in the same words in several filings, read to
different statuses or kinds. Groups the generic reader's rows by company, MW and the figure's own measure words; prints
a group whose rows differ in status or in load kind (by its first word). No request, no model.
    python -I runs/c940/status_drift.py TABLE_DIR"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))]
g = collections.defaultdict(list)
for r in rows:
    if not r["x_reader"].startswith("runs/c925/large_load_rows.py") or not r["mw"]:
        continue
    m = re.sub(r"[^a-z ]", "", r["x_measure_words"].lower()).split()
    g[(r["x_slug"], r["mw"], " ".join(m[-6:]))].append(r)
n = 0
for k, rs in sorted(g.items()):
    st = {r["status"] for r in rs}
    kd = {r["x_load_kind"].split(" (")[0].split(";")[0] for r in rs}
    if len(st) > 1 or len(kd) > 1:
        n += 1
        print(f"G{n} {k[0]} {k[1]} <{k[2]}>")
        for r in sorted(rs, key=lambda r: r["event_date"]):
            print(f"   {r['event_date']} {r['status']:15} st={r['x_state']:3} [{r['x_stage_words'][:30]}]({r['x_stage_basis'][:22]}) kind={r['x_load_kind'][:45]}")
print("groups", n)
