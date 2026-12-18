"""Chain 940 (session 26023): one verdict for each kept row the eye reads drew, on a given table.

An eye read's verdict counts for a row of the table only if the row it judged has the same fields as the table's row now
(mw, status, stage words, date words, parties, state, kind and owner, as the draw printed them); a verdict on a row a mend
has since changed does not count. Where the counting verdicts agree, that is the row's verdict. Where they differ, the
row is settled by HAND (runs/c940/settle_hand.py, each group with its reason), and a row that differs with no hand entry is
printed and stops the script (exit 1). A hand entry also settles a row whose reads agree, where they were given before an
open question was raised. Writes docs/state/c940/settled_verdicts.csv and prints the counts.
    python -I runs/c940/settle_verdicts.py runs/c940/table131 > runs/c940/probe_ns/settle_verdicts131.out
"""
import collections, csv, glob, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T = sys.argv[1]
OUT = "docs/state/c940/settled_verdicts.csv"
FIELDS = [("mw", "mw"), ("status", "status"), ("stage_words", "x_stage_words"), ("date_words", "x_service_date_words"),
          ("parties", "parties"), ("state", "x_state"), ("load_kind", "x_load_kind"), ("whose", "x_whose")]
CUT = {"load_kind": 40, "whose": 30}  # sample_eye.py writes these fields cut to this length
HAND = {}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from settle_hand import HAND  # runs/c940/settle_hand.py: event_id -> (verdict, reason)
except ImportError:
    pass
tab = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(T, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
key = lambda d: int(re.sub(r"\D", "", os.path.basename(os.path.normpath(d))) or 0)
got, stale = collections.defaultdict(list), collections.Counter()
for d in sorted(glob.glob("runs/c940/eye*/"), key=key):
    if not all(os.path.exists(os.path.join(d, f)) for f in ("kept_60.csv", "kept_60_sample.csv")):
        continue
    e = os.path.basename(os.path.normpath(d))
    s = list(csv.DictReader(open(os.path.join(d, "kept_60_sample.csv"), encoding="utf-8")))
    v = list(csv.reader(open(os.path.join(d, "kept_60.csv"), encoding="utf-8")))[1:]
    for a, b in zip(s, v):
        r = tab.get(a["event_id"])
        if r is None:
            stale["row no longer in the table"] += 1
            continue
        if any(a[x] != r[y][:CUT.get(x, len(r[y]))] for x, y in FIELDS):  # the draw keeps the kind to 40 characters, the owner to 30
            stale["row changed since"] += 1
            continue
        got[a["event_id"]].append((e, b[1].strip(), b[2]))
rows, unsettled, counts, how = [], [], collections.Counter(), collections.Counter()
for k, vs in got.items():
    kinds = {v for _, v, _ in vs}
    r = tab[k]
    if k in HAND:  # a hand entry wins also where the reads agree: a verdict given before a question was raised
        verdict, basis = HAND[k][0], "settled by hand: " + HAND[k][1]
        how["by hand"] += 1
    elif len(kinds) == 1:
        verdict, basis = vs[-1][1], f"{len(vs)} eye read(s) agree"
        how["agree"] += 1
    elif False:
        verdict, basis = HAND[k][0], "settled by hand: " + HAND[k][1]
        how["by hand"] += 1
    else:
        unsettled.append((k, r, vs))
        continue
    counts[verdict] += 1
    rows.append({"event_id": k, "slug": r["x_slug"], "filed": r["event_date"], "mw": r["mw"], "status": r["status"],
                 "verdict": verdict, "basis": basis, "eye_reads": " ".join(f"{e}:{v}" for e, v, _ in vs)})
for k, r, vs in unsettled:
    print("UNSETTLED", k, r["x_slug"], r["event_date"], r["mw"], r["status"], r["x_stage_words"], "|", r["x_state"], "|", r["x_load_kind"][:50])
    for e, v, t in vs:
        print(f"     {e}: {v} {t[:110]!r}")
print("verdicts not counted:", dict(stale))
print("rows of the table drawn with a counting verdict:", len(got), "agree:", how["agree"], "by hand:", how["by hand"], "unsettled:", len(unsettled))
if unsettled:
    sys.exit(1)
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(sorted(rows, key=lambda x: (x["slug"], x["filed"], x["event_id"])))
n = sum(counts.values())
print(f"settled verdicts of {n} rows of {os.path.basename(os.path.normpath(T))}:", dict(counts), f"right {counts['right']/n:.1%}", "->", OUT)
