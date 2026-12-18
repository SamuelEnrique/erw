"""Chain 940 (session 26023): a targeted eye read. Draws up to 60 kept rows whose settled verdict rests on two eye reads
and no hand entry (docs/state/c940/settled_verdicts.csv), with a fixed seed, in the columns eye_print.py reads, so that
each gets a third read, blind. No request, no model.
    python -I runs/c940/sample_tworead.py TABLE_DIR EYE_DIR SEED
"""
import csv, os, random, sys
t, eye, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
here = os.path.dirname(os.path.abspath(__file__))
S = {r["event_id"]: r for r in csv.DictReader(open(os.path.join(here, "..", "..", "docs", "state", "c940", "settled_verdicts.csv"), encoding="utf-8"))}
want = sorted(e for e, r in S.items() if len(r["eye_reads"].split()) <= 2 and not r["basis"].startswith("settled by hand"))
rows = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
want = [e for e in want if e in rows]
pick = random.Random(seed).sample(want, min(60, len(want)))
os.makedirs(eye, exist_ok=True)
cols = ["n", "event_id", "slug", "filed", "mw", "status", "stage_words", "date_words", "parties", "state", "load_kind", "whose", "verdict", "note"]
with open(os.path.join(eye, "kept_60_sample.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(cols)
    for n, e in enumerate(pick, 1):
        r = rows[e]
        w.writerow([n, e, r["x_slug"], r["event_date"], r["mw"], r["status"], r["x_stage_words"], r["x_service_date_words"], r["parties"], r["x_state"], r["x_load_kind"][:40], r["x_whose"][:30], "", ""])
print(f"rows on two reads or fewer, no hand entry: {len(want)}; drawn {len(pick)} -> {eye}/kept_60_sample.csv")
