"""Chain 940 (session 26001): the eye-read samples of Part A. 60 kept rows of the generic reader and 60 dropped
sentences (a sentence of the extract from which the reader took no row), drawn with a fixed seed; each printed with
its sentence so it can be read by eye. No request, no model.
    python -I runs/c940/sample_eye.py TABLE_DIR OUT_DIR [--seed N] [--exclude EARLIER_OUT_DIR] [--exclude-settled SETTLED_CSV] [--reads-once SETTLED_CSV] [--fewest SETTLED_CSV] [--n N]
--fewest (session 26023, C940-484) draws the N rows the fewest eye reads have judged (by settled_verdicts.csv's eye_reads),
ties broken by the seed, so that a read goes where a verdict rests on the fewest reads; without it the draw is as before.
A second draw (session 26006, seed 9402) leaves out the rows and sentences of the first, whose read led the mends.
"""
import csv
import re, glob, hashlib, json, os, random, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(HERE, "..", "c925", "extract")
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))]
sent = {}
for f in glob.glob(os.path.join(EX, "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        h = hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest()
        sent.setdefault(h, rec)
gen = [r for r in rows if r["x_reader"].startswith("runs/c925/large_load_rows.py") and r["x_sentence_sha1"]]
used = {r["x_sentence_sha1"] for r in gen}
a = sys.argv[3:]
seed = int(a[a.index("--seed") + 1]) if "--seed" in a else 940
ex_ids, ex_sha = set(), set()
if "--exclude" in a:
    for exd in a[a.index("--exclude") + 1].split(","):  # several earlier draws, comma-separated
        ex_ids |= {r["event_id"] for r in csv.DictReader(open(os.path.join(exd, "kept_60.csv"), encoding="utf-8"))}
        ex_sha |= {r["sha1"] for r in csv.DictReader(open(os.path.join(exd, "dropped_60.csv"), encoding="utf-8"))}
if "--exclude-settled" in a:  # session 26023: leave out the rows docs/state/c940/settled_verdicts.csv already gives a verdict
    ex_ids |= {r["event_id"] for r in csv.DictReader(open(a[a.index("--exclude-settled") + 1], encoding="utf-8"))}
gen = [r for r in gen if r["event_id"] not in ex_ids]
if "--reads-once" in a:  # session 26023: only the rows one eye read alone has judged (settled_verdicts.csv), for a blind second read
    once = {r["event_id"] for r in csv.DictReader(open(a[a.index("--reads-once") + 1], encoding="utf-8")) if len(re.findall(r"eye\d+:", r["eye_reads"])) == 1}  # C940-302: "known limits" holds a space; split() miscounted
    gen = [r for r in gen if r["event_id"] in once]
NK = int(a[a.index("--n") + 1]) if "--n" in a else 60
rnd = random.Random(seed)
if "--fewest" in a:  # session 26023 (C940-484): the NK rows with the fewest eye reads; a stable sort keeps the seed's order in a tie
    nreads = {r["event_id"]: len(re.findall(r"eye\d+:", r["eye_reads"])) for r in csv.DictReader(open(a[a.index("--fewest") + 1], encoding="utf-8"))}
    kept = sorted(rnd.sample(gen, len(gen)), key=lambda r: nreads.get(r["event_id"], 0))[:NK]
else:
    kept = rnd.sample(gen, min(NK, len(gen)))  # session 26023: by the sixteenth draw only 9 were left unread
pool = sorted(h for h in sent if h not in used and h not in ex_sha)
dropped = rnd.sample(pool, min(60, len(pool)))  # session 26023: by the twelfth draw only 10 were left unread
with open(os.path.join(out, "kept_60.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["n", "event_id", "slug", "filed", "mw", "status", "stage_words", "date_words", "parties", "state", "load_kind", "whose", "verdict", "note"])
    for i, r in enumerate(kept, 1):
        w.writerow([i, r["event_id"], r["x_slug"], r["event_date"], r["mw"], r["status"], r["x_stage_words"], r["x_service_date_words"], r["parties"], r["x_state"], r["x_load_kind"][:40], r["x_whose"][:30], "", ""])
        s = sent.get(r["x_sentence_sha1"], {})
        print(f"K{i} {r['x_slug']} {r['event_date']} mw={r['mw']} [{r['x_value_as_written']} {r['x_unit_as_written']}] status={r['status']} stage=[{r['x_stage_words']}]({r['x_stage_basis']}) date=[{r['x_service_date_words']}] who={r['parties']} st={r['x_state']} kind={r['x_load_kind'][:30]} whose={r['x_whose'][:30]} meas=<{r['x_measure_words']}>")
        print("   CTX:", s.get("context", "")[-300:])
        print("   S:", s.get("sentence", "")[:900])
with open(os.path.join(out, "dropped_60.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["n", "sha1", "slug", "filed", "doc_url", "verdict", "note"])
    for i, h in enumerate(dropped, 1):
        s = sent[h]
        w.writerow([i, h, s["slug"], s["filed"], s["doc_url"], "", ""])
        print(f"D{i} {s['slug']} {s['filed']} {s['form']}")
        print("   CTX:", s.get("context", "")[-300:])
        print("   S:", s["sentence"][:900])
