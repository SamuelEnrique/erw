"""Chain 940 (session 26023): the rows of a table whose present reading was never read by eye. Every kept row of the
eye draws (runs/c940/eye*/kept_60.csv) records the reading it was read with; a row of TABLE whose present status,
stage words, date words, company, state and kind (first 40 characters) match no reading read "right" is listed, so
it can be read again. No request, no model.
    python -I runs/c940/reread_changed.py TABLE_DIR OUT_CSV
"""
import csv, glob, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, out = sys.argv[1], sys.argv[2]
B = os.path.dirname(os.path.abspath(__file__))
F = ["mw", "status", "stage_words", "date_words", "parties", "state", "load_kind"]
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))]
good, anyv = {}, {}
for d in sorted(glob.glob(os.path.join(B, "eye*", "kept_60.csv"))):
    for r in csv.DictReader(open(d, encoding="utf-8")):
        k = tuple(r[f] for f in F)
        anyv.setdefault(r["event_id"], []).append((os.path.basename(os.path.dirname(d)), r["verdict"], k))
        if r["verdict"] == "right":
            good.setdefault(r["event_id"], set()).add(k)
n = 0
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["event_id", "slug", "filed", "mw", "status", "stage_words", "date_words", "parties", "state", "load_kind", "last_read", "last_verdict"])
    for r in rows:
        if r["event_id"] not in anyv:
            continue
        cur = (r["mw"], r["status"], r["x_stage_words"], r["x_service_date_words"], r["parties"], r["x_state"], r["x_load_kind"][:40])
        if cur in good.get(r["event_id"], set()):
            continue
        last = anyv[r["event_id"]][-1]
        w.writerow([r["event_id"], r["x_slug"], r["event_date"], *cur, last[0], last[1]])
        n += 1
print("rows read with another reading, or never read right:", n, "of", len(rows), "; never drawn:", sum(r["event_id"] not in anyv for r in rows))
