"""Chain 940, Part B: print each figure a parent's filings gave that the table did not take, with 150 characters each
side of it in its sentence, to check by eye that no load was missed. No request.
    python -I runs/c940/partb/show_not_taken.py TABLE_DIR SLUG [WHY_REGEX]
"""
import csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
EXT = os.path.join(HERE, "..", "..", "c925", "extract")
tab, slug = sys.argv[1], sys.argv[2]
why = re.compile(sys.argv[3]) if len(sys.argv) > 3 else None
nt = [r for r in csv.DictReader(l for l in open(os.path.join(tab, "not_taken.csv"), encoding="utf-8") if not l.startswith("#"))
      if r["slug"] == slug and (not why or why.search(r["why"]))]
recs = [json.loads(l) for l in open(os.path.join(EXT, slug + ".jsonl"), encoding="utf-8")]
seen = set()
for r in nt:
    for rec in recs:
        if rec.get("doc_url", rec.get("url")) != r["doc_url"] and rec["filed"] != r["filed"]:
            continue
        i = rec["sentence"].find(r["figure"])
        if i < 0:
            continue
        w = re.sub(r"\s+", " ", rec["sentence"][max(0, i - 150):i + len(r["figure"]) + 150])
        k = (r["figure"], w[:120])
        if k in seen:
            continue
        seen.add(k)
        print(f"{r['filed']} [{r['figure']}] {r['why']}\n    ...{w}...")
        break
