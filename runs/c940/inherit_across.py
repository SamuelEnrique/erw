"""Session 26023: rows whose stage came from "the figure before it" while a bullet, check mark or full stop stands
between that figure and this one: a stage carried across an item boundary may be another item's. Reading aid only.
    python -I runs/c940/inherit_across.py TABLE_DIR"""
import csv, glob, hashlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "C:/Users/Shared/Documents/erw-c940/runs/c925")
import large_load_rows as R
t = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(t + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
sent = {}
for f in glob.glob("C:/Users/Shared/Documents/erw-c940/runs/c925/extract/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
BOUND = re.compile(r"[\u2022\u25aa\u2713\u25cf\u25a0\u27a2]|\.\s+[A-Z]|;\s")
seen, n = set(), 0
for r in rows:
    if r["x_stage_basis"] != "the figure before it":
        continue
    s = sent.get(r["x_sentence_sha1"], "")
    figs = list(R.FIG.finditer(s))
    idx = [i for i, m in enumerate(figs) if m.group(0).startswith(r["x_value_as_written"])]
    if not idx:
        continue
    for i in idx:
        if i == 0:
            continue
        gap = s[figs[i - 1].end():figs[i].start()]
        if BOUND.search(gap):
            k = (r["x_slug"], r["mw"], s[max(0, figs[i - 1].start() - 60):figs[i].end() + 60])
            if k in seen:
                break
            seen.add(k); n += 1
            print(f"I{n} {r['x_slug']} {r['event_date']} mw={r['mw']} {r['status']} stage=[{r['x_stage_words']}] kind={r['x_load_kind'][:40]}")
            print("   ..." + re.sub(r"\s+", " ", s[max(0, figs[i - 1].start() - 220):figs[i].end() + 100]) + "...")
            break
print(f"distinct: {n} of {sum(1 for r in rows if r['x_stage_basis']=='the figure before it')} rows with the stage of the figure before")
