"""Session 26023: rows with no state whose own sentence names exactly one US state (by full name), and the state
basis the reader gave. Reading aid only.
    python -I runs/c940/nostate_onestate.py TABLE_DIR"""
import csv, glob, hashlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
ST = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","Florida","Georgia","Hawaii","Idaho",
      "Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi",
      "Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio",
      "Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia",
      "Washington","West Virginia","Wisconsin","Wyoming"]
RX = re.compile(r"\b(" + "|".join(sorted(ST, key=len, reverse=True)) + r")\b")
rows = [r for r in csv.DictReader(l for l in open(t + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
sent = {}
for f in glob.glob("C:/Users/Shared/Documents/erw-c940/runs/c925/extract/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
seen, n = set(), 0
for r in rows:
    if r["x_state"] or r["status"] == "none named":
        continue
    s = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], ""))
    found = sorted({m.group(1) for m in RX.finditer(s)})
    if len(found) != 1:
        continue
    k = (r["x_slug"], r["mw"], s[:100])
    if k in seen:
        continue
    seen.add(k); n += 1
    i = s.find(r["x_value_as_written"])
    print(f"S{n} {r['x_slug']} {r['event_date']} mw={r['mw']} {r['status']} state_basis=[{r['x_state_basis']}] names={found}")
    print("   ..." + s[max(0, i - 220): i + 180] + "...")
print(f"distinct: {n} of {sum(1 for r in rows if not r['x_state'] and r['status'] != 'none named')} rows with no state")
