"""Chain 940 (session 26023, C940-346): each stage word (as written, case folded, footnote marks taken off) against the
statuses its rows read. A word that reads two statuses is listed with its rows, to be read. No request.
    python -I runs/c940/probe_ids/stage_status.py TABLE_DIR"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
g = collections.defaultdict(list)
for r in rows:
    w = re.sub(r"[\d()]+$", "", r["x_stage_words"].strip().lower()).strip()
    if w:
        g[w].append(r)
n = 0
for w, rs in sorted(g.items()):
    st = collections.Counter(r["status"] for r in rs)
    if len(st) > 1:
        n += 1
        print(f"{w!r}: {dict(st)}")
        for s in st:
            ex = [r for r in rs if r["status"] == s][:3]
            for r in ex:
                print(f"    {s:16s} {r['event_id'][5:]} {r['x_slug']} {r['event_date']} {r['mw']} basis={r['x_stage_basis'][:30]} reader={r['x_reader'][:25]}")
print(f"stage words: {len(g)}; reading more than one status: {n}")
