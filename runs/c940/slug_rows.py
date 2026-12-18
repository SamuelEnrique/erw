"""Print one company's rows of a table (filed from a date): filed, MW, status, stage words, value as written, a text cut.
    python -I runs/c940/slug_rows.py <table dir> <slug> [from date] [mw]"""
import csv, sys
t, slug = sys.argv[1], sys.argv[2]
since = sys.argv[3] if len(sys.argv) > 3 else ""
mw = sys.argv[4] if len(sys.argv) > 4 else ""
with open(f"{t}/large_load_utility_filings.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(l for l in f if not l.startswith("#")))
for r in rows:
    if r["x_slug"] == slug and r["event_date"] >= since and (not mw or float(r["mw"] or 0) == float(mw)):
        print(r["event_date"], r["mw"], r["status"], "|", r["x_stage_words"], "|", r["x_stage_basis"], "|", r["x_value_as_written"], "|", r["x_text"][:110])
