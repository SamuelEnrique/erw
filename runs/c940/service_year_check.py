"""Chain 940 (session 26023): each row's x_service_year against its x_service_date_words and its filing year. Prints the
rows whose year is not in the words, whose year is before the filing's, and the counts. Reads only.
    python -I runs/c940/service_year_check.py TABLE_DIR"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))]
c = collections.Counter()
odd = []
for r in rows:
    y, w = r["x_service_year"], r["x_service_date_words"]
    if not y and not w:
        c["neither"] += 1; continue
    if y and not w:
        c["year, no words"] += 1; odd.append(("year, no words", r)); continue
    if w and not y:
        c["words, no year"] += 1; odd.append(("words, no year", r)); continue
    yy = re.findall(r"(?:19|20)\d\d", w)
    short = re.findall(r"'(\d\d)\b|\b(\d\d)F\b", w)
    if y in yy or any(("20" + (a or b)) == y for a, b in short):
        c["year in the words"] += 1
    else:
        c["year not in the words"] += 1; odd.append(("year not in the words", r))
    if int(y) < int(r["event_date"][:4]):
        c["year before the filing's"] += 1; odd.append(("year before the filing's", r))
print(dict(c))
for k, r in odd:
    print(f"{k}: {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} y={r['x_service_year']} words={r['x_service_date_words']!r} | {r['x_text'][:120]}")
