"""Chain 940 (session 26023): kept rows that two eye reads judged differently (by row id), with each verdict, its note and
the eye read that gave it. Reads runs/c940/eye*/kept_60_sample.csv and kept_60.csv; writes nothing.
    python -I runs/c940/verdict_conflicts.py > runs/c940/probe_ns/verdict_conflicts.out
"""
import collections, csv, glob, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
seen, row = collections.defaultdict(list), {}
key = lambda d: int(re.sub(r"\D", "", os.path.basename(os.path.normpath(d))) or 0)
for d in sorted(glob.glob("runs/c940/eye*/"), key=key):
    if not all(os.path.exists(os.path.join(d, f)) for f in ("kept_60.csv", "kept_60_sample.csv")):
        continue
    s = list(csv.reader(open(os.path.join(d, "kept_60_sample.csv"), encoding="utf-8")))[1:]
    v = list(csv.reader(open(os.path.join(d, "kept_60.csv"), encoding="utf-8")))[1:]
    for a, b in zip(s, v):
        seen[a[1]].append((os.path.basename(os.path.normpath(d)), b[1].strip(), b[2]))
        row[a[1]] = a[2:6]
n = 0
by = collections.Counter()
for k, vs in seen.items():
    kinds = {v for _, v, _ in vs}
    if len(kinds) > 1:
        n += 1
        by[tuple(sorted(kinds))] += 1
        print(k, *row[k])
        for e, v, t in vs:
            print(f"     {e}: {v} {t[:120]!r}")
print("rows drawn:", len(seen), "rows judged differently:", n, dict(by))
