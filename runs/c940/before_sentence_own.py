"""Session 26023: list rows whose stage came from "the sentence before" while their own sentence, within 160
characters of the figure, holds a stage word
(agreement, contract, signed, request, application, study, pipeline, queue, LOI, in service, energized, serving).
Reading aid only; writes nothing but its print.
    python -I runs/c940/before_sentence_own.py TABLE_DIR"""
import csv, glob, hashlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
rows = [r for r in csv.DictReader(l for l in open(t + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
sent = {}
for f in glob.glob("C:/Users/Shared/Documents/erw-c940/runs/c925/extract/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
W = re.compile(r"\b(agreements?|contract(?:s|ed)?|signed|executed|requests?|applications?|stud(?:y|ies)|pipeline|queue|letters? of intent|LOIs?|in service|energized|serving|served|connected|negotiat\w+|discussions?|committed|ESAs?)\b", re.I)
seen = {}
for r in rows:
    if r["x_stage_basis"] != "the sentence before":
        continue
    txt = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], ""))
    v = r["x_value_as_written"]
    i = txt.find(v)
    win = txt[max(0, i - 160): i + len(v) + 160] if i >= 0 else txt[:320]
    ws = sorted({m.group(1).lower() for m in W.finditer(win)})
    if not ws:
        continue
    k = (r["x_slug"], r["mw"], win[:120])
    if k in seen:
        seen[k][1].append(r["event_date"]); continue
    seen[k] = (r, [r["event_date"]], ws, win)
n = 0
for k, (r, dates, ws, win) in seen.items():
    n += 1
    print(f"B{n} {r['x_slug']} {','.join(dates)} mw={r['mw']} {r['status']} stage=[{r['x_stage_words']}] [{r['x_value_as_written']} {r['x_unit_as_written']}] own={ws}")
    print("   ..." + win.replace("\n", " ") + "...")
print(f"distinct: {n} of {sum(1 for r in rows if r['x_stage_basis']=='the sentence before')} rows staged by the sentence before")
