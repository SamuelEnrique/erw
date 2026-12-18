"""Chain 940 (session 26023): the rows the generic reader takes from decks chain 900's readers read but did not take,
each printed with the words around its figure. Reads only.    python -I runs/c940/beside900_read.py TABLE_DIR"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sent = {}
for f in glob.glob("runs/c925/extract/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec)
n = 0
for r in csv.DictReader(l for l in open(os.path.join(sys.argv[1], "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")):
    if "did not take" in r["x_reader"] or "does not give" in r["x_reader"]:
        n += 1
        rec = sent.get(r["x_sentence_sha1"], {}); s = re.sub(r"\s+", " ", rec.get("sentence", ""))
        v = r["x_value_as_written"]; j = s.find(v); j = max(j, 0)
        print(f"B{n} {r['x_slug']} {r['event_date']} mw={r['mw']} [{r['status']}|{r['x_stage_words']}|{r['x_stage_basis']}] kind={r['x_load_kind'][:35]} whose={r['x_whose'][:30]} state={r['x_state']} util={r['parties'][:30]}")
        print("   W:", s[max(0, j - 230):j + 150])
print("rows", n)
