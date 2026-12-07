#!/usr/bin/env python3
"""D1, item 2: the weekly hunt's runs, from C:/Users/Shared/Documents/erw/runs/hunt/<day>/hunt.json and
C:/Users/Shared/Documents/erw/runs/weekly_hunt.log. Reads only.

hunt.json is written by warehouse/analysis/findings/hunt.py run() (lines 810 to 812): patterns (a list), claims
(len(results)), passed, drafts, loaded, dry_run, multiple_comparisons (since version 1.3.0), results.
Run: python d1_weekly.py > d1_weekly.out
"""
import collections
import os
import re

import d1_common as c

HUNT = c.ERW + "/runs/hunt"
LOG = c.ERW + "/runs/weekly_hunt.log"

print(f"folder listing of {HUNT}: {sorted(os.listdir(HUNT))}")
print()

log = {}
with open(LOG, encoding="utf-8", errors="replace") as f:
    lines = f.read().splitlines()
for i, line in enumerate(lines, 1):
    m = re.match(r"hunt (\S+) on (\d{4}-\d{2}-\d{2}): (\d+) patterns, (\d+) claims, (\d+) pass the (\w+) tests, (\d+) drafts, (\d+) added to the review list; (\d+) pattern", line)
    if m:
        log.setdefault(m.group(2), []).append((i, m.group(1), int(m.group(3)), int(m.group(4)), int(m.group(5)), m.group(6), int(m.group(7)), int(m.group(8)), int(m.group(9))))
print(f"log: {LOG}: {len(lines)} lines; summary lines ('hunt <version> on <day>: ...'): {sum(len(v) for v in log.values())}, days {sorted(log)}")
print(f"log: first line: {lines[0][:120]!r}")
for day, v in sorted(log.items()):
    for x in v:
        print(f"    line {x[0]}: version {x[1]}, day {day}: patterns {x[2]}, claims {x[3]}, pass {x[4]} ('the {x[5]} tests'), drafts {x[6]}, added {x[7]}, patterns not run {x[8]}")

print()
head = ("day", "version", "patterns", "claims", "held", "no claim", "tested", "passed", "drafts", "added to the review list", "dry run", "tested/draft",
        "round (multiple_comparisons)", "the log's line agrees")
print("| " + " | ".join(head) + " |")
print("|" + "---|" * len(head))
runs = []
keys_tested, keys_passed, draft_ids, keys_all = set(), set(), collections.defaultdict(list), set()
for day in sorted(os.listdir(HUNT)):
    p = os.path.join(HUNT, day, "hunt.json")
    if not os.path.isfile(p):
        continue
    j = c.load(p)
    res = j["results"]
    tested = [r for r in res if "passed" in r]
    held = [r for r in res if "license" in str(r.get("reason", "")) or "held" in str(r.get("reason", "")).split(":")[0]]
    reasons = collections.Counter(re.split(r"[:;(]", str(r.get("reason", "")))[0].strip() for r in res)
    noclaim = [r for r in res if str(r.get("reason", "")).startswith("no claim")]
    mc = j.get("multiple_comparisons")
    lg = log.get(day)
    if lg:
        x = lg[-1]
        agrees = "yes" if (x[2], x[3], x[4], x[6], x[7]) == (len(j["patterns"]), j["claims"], j["passed"], j["drafts"], j["loaded"]) else f"no: {x}"
    else:
        agrees = "no line in the log"
    k = {"day": day, "version": j["hunt_version"], "patterns": len(j["patterns"]), "claims": j["claims"], "rows": len(res), "held": len(held), "noclaim": len(noclaim),
         "tested": len(tested), "passed": j["passed"], "passed_rows": sum(1 for r in tested if r["passed"]), "drafts": j["drafts"], "loaded": j["loaded"],
         "dry": j["dry_run"], "reasons": reasons, "mc": mc, "failed": j["failed"], "ntests": collections.Counter(len(r.get("tests", [])) for r in tested)}
    runs.append(k)
    print("| " + " | ".join(str(x) for x in (day, k["version"], k["patterns"], k["claims"], k["held"], k["noclaim"], k["tested"], k["passed"], k["drafts"], k["loaded"],
                                            k["dry"], c.ratio(k["tested"], k["drafts"]),
                                            "none" if not mc else f"tested {mc.get('claims_tested')}, passing {mc.get('claims_passing')}", agrees)) + " |")
    for r in res:
        keys_all.add(r["key"])
        if "passed" in r:
            keys_tested.add(r["key"])
            if r["passed"]:
                keys_passed.add(r["key"])
        if r.get("draft_id"):
            draft_ids[r["draft_id"]].append((day, r["key"]))

print()
print("== each file against itself ==")
for k in runs:
    bad = []
    if k["claims"] != k["rows"]:
        bad.append(f"claims {k['claims']} but {k['rows']} rows")
    if k["passed"] != k["passed_rows"]:
        bad.append(f"passed {k['passed']} but {k['passed_rows']} rows passed")
    if k["rows"] != k["tested"] + k["held"] + k["noclaim"]:
        bad.append(f"rows {k['rows']} != tested {k['tested']} + held {k['held']} + no claim {k['noclaim']}")
    print(f"  {k['day']}: " + ("; ".join(bad) if bad else "agrees") + f"; tests a tested claim carries: {dict(k['ntests'])}; patterns failed: {len(k['failed'])}")
    print(f"      reasons (the words before the first colon, semicolon or bracket): {dict(k['reasons'])}")
    if k["mc"]:
        print(f"      multiple_comparisons: { {a: b for a, b in k['mc'].items() if not isinstance(b, (list, dict))} }")


def total(sel, label):
    t = {x: sum(k[x] for k in sel) for x in ("claims", "held", "noclaim", "tested", "passed", "drafts", "loaded")}
    print(f"  {label}: runs {len(sel)}; claims {t['claims']}; held grid {t['held']}; no claim {t['noclaim']}; tested {t['tested']}; passed {t['passed']}; "
          f"drafts {t['drafts']}; added {t['loaded']}; tested per draft {c.ratio(t['tested'], t['drafts'])}; claims per draft {c.ratio(t['claims'], t['drafts'])}; "
          f"tested per draft added {c.ratio(t['tested'], t['loaded'])}; passed of tested {c.ratio(t['passed'], t['tested'])}")


print()
print("== over the runs (each run tests the same patterns again: these sums count a claim once a run) ==")
total(runs, "all runs in the folder")
total([k for k in runs if not k["dry"]], "runs that are not a dry run")
total([k for k in runs if k["day"] >= "2026-11-07"], "the weekly runs 2026-11-07 to 2026-12-05")
total([k for k in runs if k["version"] == "1.3.0"], "version 1.3.0 (five tests)")
total([k for k in runs if k["version"] != "1.3.0"], "versions before 1.3.0")
total([k for k in runs if k["day"] in log], "the runs the log names")
print()
print("== counted once over all runs (a claim is a result row's 'key') ==")
print(f"  distinct keys in any run: {len(keys_all)}; ever tested: {len(keys_tested)}; ever passing: {len(keys_passed)}")
print(f"  distinct draft ids in any run's rows: {len(draft_ids)}; distinct keys drafted: {len({k for v in draft_ids.values() for _, k in v})}")
for d, v in sorted(draft_ids.items(), key=lambda x: x[1][0]):
    print(f"    {d}: {v[0][1]}: days {[x[0] for x in v]}")
nk = len({k for v in draft_ids.values() for _, k in v})
print(f"  keys ever tested per key ever drafted: {c.ratio(len(keys_tested), nk)}; per distinct draft id: {c.ratio(len(keys_tested), len(draft_ids))}")
print()
print("== item 3 for the weekly hunt: the audit's rates (analysis-model-audit-2026-11-26.md lines 85 to 89; a1.out.txt) times N ==")
print("  The audit states no single per-claim false pass rate: it states the share of no-trend series passing all five tests, by kind and length.")
print("  Only version 1.3.0 runs carry five tests a claim; the runs before carry three, which the audit did not simulate.")
RATES = {"independent years (iid)": (0.1148, 0.1555), "persistent years (AR(1), rho 0.7)": (0.3775, 0.4320), "a random walk": (0.5025, 0.8277)}
for k in runs:
    if k["version"] != "1.3.0" or k["day"] not in ("2026-10-24", "2026-12-05"):
        continue
    N, K = k["tested"], k["passed"]
    print(f"  run {k['day']}: N tested {N}, k passed {K}, k/N {K / N:.4f}")
    for kind, (lo, hi) in RATES.items():
        print(f"    {kind}: {lo:.4f} to {hi:.4f} of N = {lo * N:.1f} to {hi * N:.1f} passes if every claim were such a series and the claims were independent")
print("  (the runs of 2026-10-31 to 2026-11-28 have the same N 88 and k 25 as 2026-10-24.)")
yrs = collections.Counter()
j = c.load(os.path.join(HUNT, "2026-12-05", "hunt.json"))
for r in j["results"]:
    if "passed" in r:
        yrs[(r.get("years_after"), )] += 1
print(f"  run 2026-12-05, tested claims by 'years_after' (the full years after the first; hunt.py line 355): {dict(sorted((a[0], b) for a, b in yrs.items()))}")

print()
print("== files in each day's folder (the drafts' files beside hunt.json) ==")
for day in sorted(os.listdir(HUNT)):
    d = os.path.join(HUNT, day)
    if os.path.isdir(d):
        names = os.listdir(d)
        ids = sorted({m.group(0) for n in names for m in [re.match(r"scan-[a-z]+-[0-9a-f]+", n)] if m})
        print(f"  {day}: {len(names)} files; distinct draft ids among their names: {len(ids)}")
