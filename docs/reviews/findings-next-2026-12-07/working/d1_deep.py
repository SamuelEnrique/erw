#!/usr/bin/env python3
"""D1, item 1 and item 3 (deep hunt): each family's counts from runs/deep/2026-11-19/<folder>/<family>.json.

Reads only. Every count is of rows or keys of those files; nothing is estimated. Run:
  python d1_deep.py > d1_deep.out
"""
import collections
import os
import re

import d1_common as c

print("source: " + c.DEEP + "/<folder>/<family>.json (written by warehouse/analysis/findings/deep/builder.py run(), lines 362 to 366;")
print("        events and large_load by their own modules' run()). Keys read: candidates, claims, passed, drafts, loaded, dry_run, results.")
print("claims = the file's key 'claims' = its rows (len(results)): one a region of a candidate, held-grid and no-claim rows included.")
print("tested = rows that carry the key 'passed' (a claim the tests were run on; whole_hunt.read's rule).")
print()

rows = []
allres = []
for folder in c.folders():
    name, j = c.family_json(folder)
    k = c.counts(j)
    k.update(folder=folder, file=name, family_key=j["family"], files=len(c.draft_files(folder)))
    rows.append(k)
    for r in j["results"]:
        allres.append((folder, r))

head = ("folder", "file", "cand(key)", "cand(rows)", "claims", "held", "noclaim", "tested", "passed", "drafts", "loaded", "dry", "files",
        "tested/draft", "claims/draft", "pass/tested")
print("| " + " | ".join(head) + " |")
print("|" + "---|" * len(head))
for k in rows:
    print("| " + " | ".join(str(x) for x in (
        k["folder"], k["file"], "none" if k["candidates_key"] is None else k["candidates_key"], k["candidates_in_rows"], k["claims_key"], k["blocked"],
        k["no_claim"], k["tested"], k["passed_key"], k["drafts_key"], k["loaded"], k["dry_run"], k["files"],
        c.ratio(k["tested"], k["drafts_key"]), c.ratio(k["claims_key"], k["drafts_key"]), c.ratio(k["passed_key"], k["tested"]))) + " |")

print()
print("== consistency of each file with itself ==")
for k in rows:
    bad = []
    if k["claims_key"] != k["rows"]:
        bad.append(f"claims key {k['claims_key']} but {k['rows']} rows")
    if k["passed_key"] != k["passed_rows"]:
        bad.append(f"passed key {k['passed_key']} but {k['passed_rows']} rows passed")
    if k["drafts_key"] != k["drafted_rows"]:
        bad.append(f"drafts key {k['drafts_key']} but {k['drafted_rows']} rows drafted")
    if k["drafts_key"] != k["files"]:
        bad.append(f"drafts key {k['drafts_key']} but {k['files']} scan-deep-<id>.json files in the folder")
    if k["rows"] != k["tested"] + k["blocked"] + k["no_claim"]:
        bad.append(f"rows {k['rows']} != tested {k['tested']} + held {k['blocked']} + no claim {k['no_claim']}")
    if k["candidates_key"] is not None and k["candidates_key"] != k["candidates_in_rows"]:
        bad.append(f"candidates key {k['candidates_key']} but {k['candidates_in_rows']} candidates have rows")
    print(f"  {k['folder']}: " + ("; ".join(bad) if bad else "agrees (claims = rows, passed, drafts, files, rows = tested + held + no claim)"))


def total(sel, label):
    t = {x: sum(k[x] for k in sel) for x in ("claims_key", "blocked", "no_claim", "tested", "passed_key", "drafts_key", "loaded", "files", "candidates_in_rows")}
    ck = sum(k["candidates_key"] for k in sel if k["candidates_key"] is not None)
    nk = sum(1 for k in sel if k["candidates_key"] is None)
    print(f"  {label}: folders {len(sel)}; candidates by key {ck} (in {len(sel) - nk} files; {nk} files have no key), candidates with rows {t['candidates_in_rows']}; "
          f"claims {t['claims_key']}; held grid {t['blocked']}; no claim {t['no_claim']}; tested {t['tested']}; passed {t['passed_key']}; "
          f"drafts {t['drafts_key']}; loaded {t['loaded']}; draft files {t['files']}; tested per draft {c.ratio(t['tested'], t['drafts_key'])}; "
          f"claims per draft {c.ratio(t['claims_key'], t['drafts_key'])}; tested per loaded draft {c.ratio(t['tested'], t['loaded'])}; "
          f"passed of tested {c.ratio(t['passed_key'], t['tested'])}; passed per draft {c.ratio(t['passed_key'], t['drafts_key'])}")
    return t


print()
print("== totals ==")
T = total(rows, "all 26 folders")
five = [k for k in rows if k["folder"] not in c.EVENT_STUDIES]
ev = [k for k in rows if k["folder"] in c.EVENT_STUDIES]
T5 = total(five, "the 23 folders tested by hunt.test_claim (the five tests)")
total(ev, "events, large_load, large_load_size (their own tests, not the five)")
total([k for k in rows if not k["dry_run"]], "the 25 folders that are not a dry run")
total([k for k in five if not k["dry_run"]], "the five-test folders that are not a dry run (22)")

print()
print("== is a claim counted twice across folders? (candidate, region) pairs ==")
pairs = collections.Counter((r["candidate"], r["region"]) for _, r in allres)
dup = {p: n for p, n in pairs.items() if n > 1}
print(f"  rows {len(allres)}; distinct (candidate, region) {len(pairs)}; pairs in more than one row {len(dup)}")
for p, n in sorted(dup.items())[:20]:
    where = sorted({f for f, r in allres if (r["candidate"], r["region"]) == p})
    print(f"    {p}: {n} rows, folders {where}")
cands = collections.defaultdict(set)
for f, r in allres:
    cands[r["candidate"]].add(f)
print(f"  distinct candidate names with rows, all folders: {len(cands)}; in more than one folder: {sorted(k for k, v in cands.items() if len(v) > 1)}")

print()
print("== the folder's draft files against the family file's 'drafts' ==")
for folder in c.folders():
    name, j = c.family_json(folder)
    listed = set(j["drafts"])
    files = [f[:-5] for f in c.draft_files(folder)]
    extra = [f for f in files if f not in listed]
    missing = [d for d in listed if d not in files]
    if not extra and not missing:
        continue
    print(f"  {folder}: {len(files)} draft files, {len(listed)} ids in {name}; {len(extra)} files not listed, {len(missing)} listed without a file")
    by = collections.Counter()
    times = collections.Counter()
    for f in extra:
        d = c.load(os.path.join(c.DEEP, folder, f + ".json"))
        by[d["flag"].get("pattern")] += 1
        times[str(d["card"].get("computed_at"))[:16]] += 1
    print(f"    the files not listed, by candidate (flag.pattern): {dict(by)}")
    print(f"    their card.computed_at, to the minute: {dict(sorted(times.items()))}")
    print(f"    {name}: computed_at {j.get('computed_at')}, candidates {j.get('candidates')}")
    in_rows = {r['candidate'] for r in j['results']}
    print(f"    candidates of the unlisted files that have rows in {name}: {sorted(set(by) & in_rows)}; that have none: {sorted(set(by) - in_rows)}")

print()
print("== tested claims: why a claim failed (the tests named in 'reason'), the five-test folders ==")
fail = collections.Counter()
ntest = 0
for f, r in allres:
    if f in c.EVENT_STUDIES or "passed" not in r:
        continue
    ntest += 1
    if not r["passed"]:
        for t in r.get("tests", []):
            if not t["passed"]:
                fail[t["name"]] += 1
print(f"  tested {ntest}; failed {sum(1 for f, r in allres if f not in c.EVENT_STUDIES and 'passed' in r and not r['passed'])}")
for n, v in fail.most_common():
    print(f"    failed '{n}': {v}")

print()
print("== tested claims by span of years (last_year minus first_year plus 1), the five-test folders ==")
span = collections.Counter()
span_pass = collections.Counter()
for f, r in allres:
    if f in c.EVENT_STUDIES or "passed" not in r:
        continue
    try:
        s = int(str(r["last_year"])[:4]) - int(str(r["first_year"])[:4]) + 1
    except (ValueError, TypeError):
        s = "not a year"
    span[s] += 1
    span_pass[s] += 1 if r["passed"] else 0
for s in sorted(span, key=lambda x: (isinstance(x, str), x)):
    print(f"    span {s}: tested {span[s]}, passed {span_pass[s]}")
print("  (a span is the most full years a claim can rest on; a year between may be missing. The files do not keep the count of full years.)")
print("  grouped:")
for lo, hi in ((2, 5), (6, 8), (9, 12), (13, 24), (25, 36), (37, 46)):
    t = sum(v for s, v in span.items() if isinstance(s, int) and lo <= s <= hi)
    p = sum(v for s, v in span_pass.items() if isinstance(s, int) and lo <= s <= hi)
    print(f"    span {lo} to {hi}: tested {t}, passed {p}, passed of tested {c.ratio(p, t)}")
print(f"    all spans: tested {sum(span.values())}, passed {sum(span_pass.values())}")

print()
print("== rows whose region words name a held or paused grid (ISO-NE, MISO, NYISO, SPP): counts only, no figure ==")
print("  builder.run marks a row 'a grid that needs a license or is held' only when hunt.grid_of(region) names one; rows so marked, all folders: "
      f"{sum(1 for f, r in allres if r.get('reason') == c.BLOCKED)}")
GRID = re.compile(r"\b(NYISO|NYIS|ISO-NE|ISNE|MISO|SPP|SWPP|New York Independent System Operator|ISO New England|Midcontinent Independent|Southwest Power Pool)\b")
hits = collections.defaultdict(list)
for f, r in allres:
    if GRID.search(str(r.get("words", ""))) or GRID.search(str(r.get("region", "")).upper().replace("_", " ")):
        hits[f].append(r)
allhits = [r for v in hits.values() for r in v]
print(f"  rows whose 'words' or 'region' carry one of those grids' names: {len(allhits)}; tested {sum(1 for r in allhits if 'passed' in r)}; "
      f"passed {sum(1 for r in allhits if r.get('passed'))}; drafted {sum(1 for r in allhits if r.get('drafted'))} "
      f"(of them outside the dry run the_rest: {sum(1 for f, v in hits.items() if f != 'the_rest' for r in v if r.get('drafted'))})")
for f, v in sorted(hits.items()):
    for r in v:
        if r.get("drafted"):
            print(f"      drafted, {f}: region {r['region']}: words: {r['words']}")
for f, v in sorted(hits.items()):
    print(f"    {f}: rows {len(v)}, tested {sum(1 for r in v if 'passed' in r)}, passed {sum(1 for r in v if r.get('passed'))}, drafted {sum(1 for r in v if r.get('drafted'))}: "
          f"drafted slugs {[c.slug_of(r['candidate'], r['region']) for r in v if r.get('drafted')]}")
print("  (EIA's own regions for New York and New England, such as rp_can_ny and rn_ne of the trade folder, carry no grid name and are not in this count;")
print("   docs/methods/automated_analysis_findings.md line 177 names them.)")

print()
print("== item 3: what the audit's own rates give (docs/reviews/analysis-model-audit-2026-11-26.md lines 85 to 89; a1.out.txt) ==")
print("  The audit states no single per-claim false pass rate. It states a share passing all five tests for three kinds of series with no trend,")
print("  at six lengths (a1.out.txt, share_passing_all_five). Lowest and highest of each row, times the claims tested here:")
RATES = {"independent years (iid)": (0.1148, 0.1555), "persistent years (AR(1), rho 0.7)": (0.3775, 0.4320), "a random walk": (0.5025, 0.8277)}
for label, N, K in (("five-test folders, all 23", T5["tested"], T5["passed_key"]),):
    print(f"  {label}: N tested {N}, k passed {K}, k/N {K / N:.4f}")
    for kind, (lo, hi) in RATES.items():
        print(f"    {kind}: {lo:.4f} to {hi:.4f} of N = {lo * N:.1f} to {hi * N:.1f} passes if every claim were such a series and the claims were independent")
print("  Not said by this arithmetic: the claims are not independent (regions of one candidate share years and causes), the series are not of one kind,")
print("  and a1 ran with n_floor 1 (the 'sample large enough' test always passed), where the hunt's candidates set their own floors.")
