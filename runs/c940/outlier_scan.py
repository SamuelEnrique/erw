"""Chain 940 (session 26023): figures at the edges of the table, for reading. The smallest and largest MW by status;
service years before the filing year or more than 15 years after it; a value as written that differs from mw by a
factor other than 1 or 1,000 (a unit misread). Reads a built table; writes nothing.
    python -I runs/c940/outlier_scan.py TABLE_DIR > runs/c940/probe_ns/outlier_scan.out
"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
rows = [r for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")) if r["mw"]]
by = collections.defaultdict(list)
for r in rows:
    by[r["status"]].append(r)
for st, rs in sorted(by.items()):
    rs.sort(key=lambda r: float(r["mw"]))
    print(f"== {st}: {len(rs)} rows; smallest and largest")
    for r in rs[:4] + rs[-4:]:
        print(f"   {r['mw']:>8} {r['x_slug']} {r['event_date']} [{r['x_value_as_written']} {r['x_unit_as_written']}] {r['x_stage_words'][:40]} | {r['x_whose'][:30]}")
print("== service years before the filing year, or more than 15 years after")
for r in rows:
    if r["x_service_year"]:
        y, f = int(r["x_service_year"]), int(r["event_date"][:4])
        if y < f or y > f + 15:
            print(f"   {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} year={y} words=[{r['x_service_date_words']}]")
print("== value as written against mw")
for r in rows:
    try:
        v = float(re.sub(r"[^\d.]", "", r["x_value_as_written"]) or "nan")
    except ValueError:
        print("   unreadable", r["x_slug"], r["event_date"], r["x_value_as_written"]); continue
    u = r["x_unit_as_written"].lower()
    k = 1000 if u.startswith(("gw", "gigawatt")) else 1 if u.startswith(("mw", "megawatt")) else None
    if k is None or abs(v * k - float(r["mw"])) > 0.5:
        print(f"   {r['x_slug']} {r['event_date']} mw={r['mw']} written=[{r['x_value_as_written']}] unit=[{r['x_unit_as_written']}]")
