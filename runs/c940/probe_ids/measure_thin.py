"""Chain 940 (session 26023, C940-352): rows with a figure whose measure words are two words or fewer and hold no load
word, with their settled verdicts. No request, no model.
    python -I runs/c940/probe_ids/measure_thin.py TABLE_DIR SETTLED_VERDICTS_CSV"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t, sv = sys.argv[1], sys.argv[2]
S = {r["event_id"]: r for r in csv.DictReader(open(sv, encoding="utf-8"))}
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")) if r["mw"]]
LOAD = re.compile(r"(?i)load|demand|electric|power|pipeline|request|TSA|agreement|contract|capacity|need|queue|interest|data|customer|study|studies|energ|MW|GW|serv")
print("rows with a figure, by number of measure words (6 = six or more):", sorted(collections.Counter(min(len(r["x_measure_words"].split()), 6) for r in rows).items()))
thin = [r for r in rows if len(r["x_measure_words"].split()) <= 2 and not LOAD.search(r["x_measure_words"])]
print("two words or fewer and no load word:", len(thin), dict(collections.Counter(S[r["event_id"]]["verdict"] if r["event_id"] in S else "(not settled)" for r in thin)))
for r in thin:
    s = S.get(r["event_id"], {})
    print(f"- {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} {r['x_measure_words']!r} | {s.get('verdict', '(not settled)')} | {s.get('basis', '')[:90]}")
