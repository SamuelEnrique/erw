"""Chain 940: rows of one table build not in another, and status changes, by (source_url, x_value_as_written, x_sentence_sha1 or
event_id). python -I runs/c940/diff_tables.py OLD_DIR NEW_DIR"""
import csv, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
rd = lambda p: [r for r in csv.DictReader(l for l in open(p, encoding="utf-8") if not l.startswith("#"))]
a = {r["event_id"]: r for r in rd(sys.argv[1] + "/large_load_utility_filings.csv")}
b = {r["event_id"]: r for r in rd(sys.argv[2] + "/large_load_utility_filings.csv")}
gone = [r for k, r in a.items() if k not in b]
new = [r for k, r in b.items() if k not in a]
chg = [(a[k], b[k]) for k in a if k in b and (a[k]["status"], a[k]["x_whose"][:14]) != (b[k]["status"], b[k]["x_whose"][:14])]
print("gone", len(gone), Counter(r["x_slug"] for r in gone).most_common(10))
for r in gone: print("  -", r["x_slug"], r["event_date"], r["mw"], r["status"], "<", r["x_measure_words"][:70], ">")
print("new", len(new))
for r in new: print("  +", r["x_slug"], r["event_date"], r["mw"], r["status"], "<", r["x_measure_words"][:70], ">")
print("changed", len(chg), Counter((x["status"], y["status"]) for x, y in chg).most_common(12))
for x, y in chg: print("  ~", y["x_slug"], y["event_date"], y["mw"], x["status"], "->", y["status"], y["x_stage_words"][:40], "|", y["x_whose"][:30])
