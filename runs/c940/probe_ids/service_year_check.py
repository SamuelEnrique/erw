"""Chain 940 (session 26023, C940-350): each row's service year against its service-date words and its filing date:
a year with no words, a year the words do not hold, and a year before the filing's own year. No request, no model.
    python -I runs/c940/probe_ids/service_year_check.py TABLE_DIR"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
by_reader, odd = collections.Counter(), []
for r in rows:
    w, y = r["x_service_date_words"], r["x_service_year"]
    if not w:
        if y:
            odd.append(("a year without words", r))
        continue
    by_reader[r["x_reader"].split(" ")[0]] += 1
    if y and y not in re.findall(r"(?:19|20)\d\d", w) and not re.search(r"'\d\d|\bF\b", w):
        odd.append(("a year the words do not hold", r))
    if y and int(y) < int(r["event_date"][:4]):
        odd.append(("a year before the filing's", r))
print("rows with service-date words, by reader:", dict(by_reader))
print("to read:", len(odd))
for why, r in odd:
    print(f"- {why}: {r['event_id'][5:]} {r['x_slug']} {r['event_date']} mw={r['mw']} words={r['x_service_date_words']!r} year={r['x_service_year']}")
