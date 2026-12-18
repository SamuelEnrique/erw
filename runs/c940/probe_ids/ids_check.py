"""Chain 940 (session 26023, C940-340): identifiers against each other on a table: the accession against the address,
the parent's CIK against the address's filer, the event date against the accession's year, and the rows with a blank
CIK, measure words or period, or not found again. No request.
    python -I runs/c940/probe_ids/ids_check.py TABLE_DIR"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
bad = collections.Counter()
for r in rows:
    u, acc = r["source_url"], r["x_accession"]
    m = re.search(r"/Archives/edgar/data/(\d+)/(\d{18})/", u)
    if not m:
        bad["address not an EDGAR archive path"] += 1; print("ADDR", r["event_id"], u[:100]); continue
    if acc.replace("-", "") != m.group(2):
        bad["accession differs from the address"] += 1; print("ACC", r["event_id"], acc, m.group(2), r["x_reader"][:40])
    if r["x_parent_cik"] and m.group(1) != r["x_parent_cik"].lstrip("0"):
        bad["address's filer is not the parent"] += 1
        print("CIK", r["event_id"], r["x_slug"], r["x_parent_cik"], "address", m.group(1), r["parties"][:40], r["event_date"])
    yy = acc.split("-")[1] if acc.count("-") == 2 else ""
    if yy and r["event_date"][2:4] != yy:
        bad["date's year differs from the accession's"] += 1; print("YEAR", r["event_id"], acc, r["event_date"])
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", r["event_date"]):
        bad["date not ISO"] += 1
for k in ("x_parent_cik", "x_measure_words", "x_period"):
    bl = [r for r in rows if not r[k]]
    print(f"blank {k}: {len(bl)}", collections.Counter((r["x_slug"], r["x_reader"][:40], r["x_form"]) for r in bl).most_common(6))
for r in rows:
    if r["x_found_again"] not in ("yes", ""):
        print("FOUND", r["event_id"], r["x_found_again"], "|", r["x_reader"][:50])
    if not r["x_parent_cik"] or not r["x_measure_words"]:
        print("BLANK", r["event_id"], r["x_slug"], r["parties"][:30], r["mw"], r["x_reader"][:50], "| cik", r["x_parent_cik"], "| measure", r["x_measure_words"][:30])
print("faults:", dict(bad), "of", len(rows))
