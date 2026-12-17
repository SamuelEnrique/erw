"""Chain 940 (session 26023): for each kept row of one eye read, the verdicts earlier eye reads gave the same row (by id),
counted. Reads runs/c940/eye*/kept_60_sample.csv and kept_60.csv; writes nothing.
    python -I runs/c940/past_verdicts.py runs/c940/eye98
"""
import collections, csv, glob, os, sys
sys.stdout.reconfigure(encoding="utf-8")
me = os.path.normpath(sys.argv[1])
past = collections.defaultdict(collections.Counter)
for d in glob.glob("runs/c940/eye*/"):
    d = os.path.normpath(d)
    if d == me or not all(os.path.exists(os.path.join(d, f)) for f in ("kept_60.csv", "kept_60_sample.csv")):
        continue
    s = list(csv.reader(open(os.path.join(d, "kept_60_sample.csv"), encoding="utf-8")))[1:]
    v = list(csv.reader(open(os.path.join(d, "kept_60.csv"), encoding="utf-8")))[1:]
    for a, b in zip(s, v):
        past[a[1]][(b[1], b[2][:70])] += 1
for i, a in enumerate(list(csv.reader(open(os.path.join(me, "kept_60_sample.csv"), encoding="utf-8")))[1:], 1):
    c = past.get(a[1])
    print(f"K{i} {a[2]} {a[3]} {a[4]} {a[5]}:", "; ".join(f"{v} '{t}' x{n}" for (v, t), n in c.most_common(3)) if c else "never drawn")
