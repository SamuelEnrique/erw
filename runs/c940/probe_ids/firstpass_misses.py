"""Chain 940 probe: how often a first pass of an eye read differs from the settled verdict.

Reads every runs/c940/eye*/ that holds kept_60_firstpass.csv (the first pass, written
before the settled verdicts were compared) and kept_60_sample.csv (the rows drawn), and
compares each first-pass verdict with docs/state/c940/settled_verdicts.csv as it stands.

Prints: the reads used; by settled verdict, rows read and first-pass agreement; by
company, the same; then each row a first pass missed at least twice, with its basis.
Then the same first passes against the settled verdicts as they stood when each read
was closed (the file in the commit before the one that added its first pass), so that a
verdict settled after the read is told apart from a first pass that missed it.
Usage: python -I runs/c940/probe_ids/firstpass_misses.py [settled_verdicts.csv]
"""
import collections
import csv
import glob
import os
import io
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
settled_path = sys.argv[1] if len(sys.argv) > 1 else "docs/state/c940/settled_verdicts.csv"
S = {r["event_id"]: r for r in csv.DictReader(open(settled_path, encoding="utf-8"))}

dirs = []
for d in glob.glob("runs/c940/eye*"):
    m = re.fullmatch(r"eye(\d+)", os.path.basename(d))
    if m and os.path.exists(os.path.join(d, "kept_60_firstpass.csv")):
        dirs.append((int(m.group(1)), d))
dirs.sort()
print(f"eye reads with a first pass: {len(dirs)} (eye{dirs[0][0]} to eye{dirs[-1][0]})")

by_row = collections.defaultdict(lambda: [0, 0, collections.Counter()])
sizes = collections.Counter()
missing = 0
for n, d in dirs:
    K = list(csv.DictReader(open(os.path.join(d, "kept_60_sample.csv"), encoding="utf-8")))
    V = list(csv.DictReader(open(os.path.join(d, "kept_60_firstpass.csv"), encoding="utf-8")))
    assert len(K) == len(V), (d, len(K), len(V))
    sizes[len(K)] += 1
    for i, (k, v) in enumerate(zip(K, V), 1):
        assert int(v["n"]) == i, (d, i, v["n"])
        s = S.get(k["event_id"])
        if s is None:
            missing += 1
            continue
        e = by_row[k["event_id"]]
        e[0] += 1
        if v["verdict"] != s["verdict"]:
            e[1] += 1
            e[2][v["verdict"]] += 1
print(f"rows drawn no longer in the settled file: {missing}")
print(f"sample sizes: {dict(sorted(sizes.items()))}")

reads = sum(e[0] for e in by_row.values())
miss = sum(e[1] for e in by_row.values())
print(f"row reads: {reads:,}; first pass as settled: {reads - miss:,} ({100 * (reads - miss) / reads:.1f}%); differing: {miss}")

print("\nby settled verdict: rows, row reads, first pass differing, share")
agg = collections.defaultdict(lambda: [0, 0, 0])
for eid, e in by_row.items():
    a = agg[S[eid]["verdict"]]
    a[0] += 1
    a[1] += e[0]
    a[2] += e[1]
for k, a in sorted(agg.items()):
    print(f"  {k:13s} {a[0]:4d} rows {a[1]:6,} reads {a[2]:4d} differing {100 * a[2] / a[1]:5.1f}%")

print("\nby settled basis: settled by hand or by eye reads")
agg = collections.defaultdict(lambda: [0, 0, 0])
for eid, e in by_row.items():
    key = (S[eid]["verdict"], "by hand" if "by hand" in S[eid]["basis"] else "by reads")
    a = agg[key]
    a[0] += 1
    a[1] += e[0]
    a[2] += e[1]
for k, a in sorted(agg.items()):
    print(f"  {k[0]:13s} {k[1]:8s} {a[0]:4d} rows {a[1]:6,} reads {a[2]:4d} differing {100 * a[2] / a[1]:5.1f}%")

print("\nby company: rows, row reads, first pass differing, share")
agg = collections.defaultdict(lambda: [0, 0, 0])
for eid, e in by_row.items():
    a = agg[S[eid]["slug"]]
    a[0] += 1
    a[1] += e[0]
    a[2] += e[1]
for k, a in sorted(agg.items(), key=lambda x: -x[1][2]):
    if a[2]:
        print(f"  {k:14s} {a[0]:4d} rows {a[1]:5,} reads {a[2]:3d} differing {100 * a[2] / a[1]:5.1f}%")

print("\nrows a first pass read differently at least twice (misses/reads, settled, slug, filed, MW, first-pass verdicts; basis)")
rows = [(e[1], e[0], eid) for eid, e in by_row.items() if e[1] >= 2]
for m_, r_, eid in sorted(rows, key=lambda x: (-x[0] / x[1], -x[0])):
    s = S[eid]
    fp = ", ".join(f"{k} {v}" for k, v in by_row[eid][2].items())
    print(f"  {m_}/{r_} {s['verdict']:12s} {s['slug']:12s} {s['filed']} {s['mw']:>7s} [{fp}] {eid}")
    print(f"      {s['basis'][:230]}")
print(f"\nrows read by a first pass: {len(by_row)}; read differently at least once: {sum(1 for e in by_row.values() if e[1])}; at least twice: {len(rows)}")


print("\n== against the settled verdicts as they stood at each read ==")
def settled_at(d):
    path = d.replace("\\", "/") + "/kept_60_firstpass.csv"
    log = subprocess.run(["git", "log", "--diff-filter=A", "--format=%H", "--", path],
                         capture_output=True, text=True, check=True).stdout.split()
    assert log, path
    body = subprocess.run(["git", "show", log[-1] + "~1:docs/state/c940/settled_verdicts.csv"],
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return {r["event_id"]: r for r in csv.DictReader(io.StringIO(body))}

then = collections.Counter()
changed_after = collections.Counter()
for n, d in dirs:
    T = settled_at(d)
    K = list(csv.DictReader(open(os.path.join(d, "kept_60_sample.csv"), encoding="utf-8")))
    V = list(csv.DictReader(open(os.path.join(d, "kept_60_firstpass.csv"), encoding="utf-8")))
    for k, v in zip(K, V):
        t = T.get(k["event_id"])
        now = S[k["event_id"]]["verdict"]
        if t is None:
            then["not in the file then"] += 1
            continue
        then["reads"] += 1
        if v["verdict"] != t["verdict"]:
            then["differing then"] += 1
            then[f"differing then, settled now {now}"] += 1
        if t["verdict"] != now:
            changed_after[(t["verdict"], now, "first pass " + ("as now" if v["verdict"] == now else "as then" if v["verdict"] == t["verdict"] else "other"))] += 1
for k, v in sorted(then.items()):
    print(f"  {k}: {v:,}")
print(f"  first pass as settled then: {100 * (then['reads'] - then['differing then']) / then['reads']:.1f}%")
print("  row reads whose settled verdict changed after the read (then, now, the first pass):")
for k, v in sorted(changed_after.items()):
    print(f"    {k[0]} -> {k[1]}, {k[2]}: {v}")
