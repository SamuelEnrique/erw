#!/usr/bin/env python3
"""D1, items 1 (the comparison with 234, 549, 364) and 4 (the forty): docs/findings against the run folders.

Reads only. A draft of docs/findings/<family>/<slug>.md is joined to a run folder of runs/deep/2026-11-19 three ways:
  id:    the id its .md names ("Draft `scan-deep-...`") is a scan-deep-<id>.json file of the folder, or an id of the
         family file's 'drafts';
  docs:  the folder's own docs/<family>/<slug>.md exists;
  slug:  a drafted row of the family file gives the same slug (builder.slug, copied in d1_common.slug_of).
Run: python d1_map.py > d1_map.out
"""
import collections
import os
import re

import d1_common as c

AUDIT = c.W2 + "/docs/reviews/findings-audit-2026-11-19.md"
SHORT = c.W2 + "/docs/reviews/findings-shortlist-2026-11-19.md"
A7 = c.W2 + "/docs/reviews/analysis-model-audit-2026-11-26/a7.out.txt"

# ---- the run folders
fam = {}            # folder -> (file name, json, counts)
by_id = {}          # draft id -> folder (a draft file in the folder)
listed = {}         # draft id -> folder (the family file's 'drafts')
by_docs = {}        # (docs family, slug) -> folder
by_slug = collections.defaultdict(set)   # slug -> folders (drafted rows)
row_of = {}         # (folder, slug) -> the result row
cand_of_id = {}     # draft id -> (candidate, region, module, chain words)
modules = collections.defaultdict(set)   # folder -> modules of its draft files
for folder in c.folders():
    name, j = c.family_json(folder)
    fam[folder] = (name, j, c.counts(j))
    for d in j["drafts"]:
        listed[d] = folder
    for f in c.draft_files(folder):
        d = c.load(os.path.join(c.DEEP, folder, f))
        by_id[d["id"]] = folder
        fl = d.get("flag", {})
        why = str((d.get("card", {}).get("hunt") or {}).get("why", ""))
        cand_of_id[d["id"]] = (fl.get("pattern"), fl.get("region"), fl.get("module"), why)
        modules[folder].add(fl.get("module"))
    docs = os.path.join(c.DEEP, folder, "docs")
    if os.path.isdir(docs):
        for df in os.listdir(docs):
            for x in os.listdir(os.path.join(docs, df)):
                if x.endswith(".md"):
                    by_docs[(df, x[:-3])] = folder
    for r in j["results"]:
        s = c.slug_of(r["candidate"], r["region"])
        row_of[(folder, s)] = r
        if r.get("drafted"):
            by_slug[s].add(folder)

# ---- docs/findings
drafts = []         # dicts: family, slug, id, chain, day
for family in sorted(os.listdir(c.FINDINGS)):
    d = os.path.join(c.FINDINGS, family)
    if not os.path.isdir(d) or family.startswith("_"):
        continue
    for x in sorted(os.listdir(d)):
        if not x.endswith(".md"):
            continue
        with open(os.path.join(d, x), encoding="utf-8") as f:
            text = f.read()
        m = re.search(r"Draft `(scan-deep-[0-9a-f]+)`[^\n]*?\(chain (\d+)\), (\d{4}-\d{2}-\d{2})", text)
        if not m:
            drafts.append({"family": family, "slug": x[:-3], "id": None, "chain": None, "day": None})
            continue
        drafts.append({"family": family, "slug": x[:-3], "id": m.group(1), "chain": int(m.group(2)), "day": m.group(3)})

print("== docs/findings: the drafts on this disk (one .md a draft; _top40 left out) ==")
print(f"  source: {c.FINDINGS}/<family>/<slug>.md, the line 'Draft `<id>` ... (chain N), <day>'")
print(f"  drafts: {len(drafts)}; whose line could not be read: {sum(1 for d in drafts if d['id'] is None)}")
bychain = collections.Counter((d["chain"], d["day"]) for d in drafts)
for k, v in sorted(bychain.items(), key=lambda x: str(x)):
    print(f"    chain {k[0]}, day {k[1]}: {v}")

for d in drafts:
    routes = []
    f_id = by_id.get(d["id"]) or listed.get(d["id"])
    if f_id:
        routes.append(("id", f_id))
    f_docs = by_docs.get((d["family"], d["slug"]))
    if f_docs:
        routes.append(("docs", f_docs))
    fs = by_slug.get(d["slug"], set())
    for x in sorted(fs):
        routes.append(("slug", x))
    d["routes"] = routes
    found = sorted({r[1] for r in routes})
    d["folders"] = found
    d["folder"] = found[0] if len(found) == 1 else None

print()
print("== each family of docs/findings: drafts, by chain, and how many join a run folder of 2026-11-19 ==")
print("| family of docs/findings | drafts | chain 164 | chain 502 | joined to a run folder | by id | by docs only or slug only | not joined | run folders joined |")
print("|---|---|---|---|---|---|---|---|---|")
tot = collections.Counter()
for family in sorted({d["family"] for d in drafts}):
    ds = [d for d in drafts if d["family"] == family]
    j = [d for d in ds if d["folders"]]
    by_i = [d for d in j if any(r[0] == "id" for r in d["routes"])]
    fo = collections.Counter(x for d in j for x in d["folders"])
    row = (family, len(ds), sum(1 for d in ds if d["chain"] == 164), sum(1 for d in ds if d["chain"] == 502), len(j), len(by_i), len(j) - len(by_i),
           len(ds) - len(j), ", ".join(f"{k} ({v})" for k, v in sorted(fo.items())) or "none")
    for i, n in enumerate(("drafts", "c164", "c502", "joined", "by_id", "other", "not")):
        tot[n] += row[i + 1]
    print("| " + " | ".join(str(x) for x in row) + " |")
print(f"| total | {tot['drafts']} | {tot['c164']} | {tot['c502']} | {tot['joined']} | {tot['by_id']} | {tot['other']} | {tot['not']} | |")
amb = [d for d in drafts if len(d["folders"]) > 1]
print(f"  drafts joined to more than one folder: {len(amb)}")
for d in amb[:20]:
    print(f"    {d['family']}/{d['slug']}: {d['routes']}")
dis = [d for d in drafts if d["folders"] and len({r[1] for r in d["routes"]}) > 1]
print(f"  drafts whose routes disagree: {len(dis)}")

print()
print("== chain 502's drafts of docs/findings that join no run folder here ==")
nj = [d for d in drafts if d["chain"] == 502 and not d["folders"]]
print(f"  {len(nj)} drafts")
for family, n in sorted(collections.Counter(d["family"] for d in nj).items()):
    print(f"    {family}: {n}: " + ", ".join(d["slug"] for d in nj if d["family"] == family))
print("== chain 164's drafts of docs/findings that join a run folder here ==")
j164 = [d for d in drafts if d["chain"] == 164 and d["folders"]]
print(f"  {len(j164)} drafts" + "".join(f"\n    {d['family']}/{d['slug']}: {d['routes']}" for d in j164[:20]))

print()
print("== draft files of the run folders that are not in docs/findings (by id) ==")
ids_docs = {d["id"] for d in drafts}
extra = collections.defaultdict(list)
for i, f in by_id.items():
    if i not in ids_docs:
        extra[f].append(i)
print(f"  draft files in the run folders: {len(by_id)}; of them in docs/findings by id: {sum(1 for i in by_id if i in ids_docs)}; not: {sum(len(v) for v in extra.values())}")
for f, v in sorted(extra.items()):
    slugs = [c.slug_of(cand_of_id[i][0], cand_of_id[i][1]) for i in v]
    same_slug = sum(1 for s in slugs if any(d["slug"] == s for d in drafts))
    print(f"    {f}: {len(v)} (dry run: {fam[f][2]['dry_run']}); of them with a draft of the same slug in docs/findings under another id: {same_slug}")

print()
print("== the chain named in each run folder's draft files (card.hunt.why) and their flag.module (the docs/findings family, not the Python file) ==")
for folder in c.folders():
    whys = collections.Counter(re.sub(r".*\((chain \d+)\).*", r"\1", cand_of_id[i][3]) for i, f in by_id.items() if f == folder)
    print(f"    {folder}: modules {sorted(str(m) for m in modules[folder])}; {dict(whys)}")

print()
print("== the audit of every draft (findings-audit-2026-11-19.md): its rows and their '19 Nov' mark ==")
rows = []
with open(AUDIT, encoding="utf-8") as f:
    for line in f:
        m = re.match(r"\| ([a-z_]+) \| \[([^\]]+)\]\(([^)]+)\) \| ([^|]*) \|", line)
        if m:
            rows.append((m.group(1), m.group(2), m.group(4).strip()))
print(f"  source: {AUDIT}, the table 'One row a draft' (columns Family, Draft, Date)")
print(f"  rows: {len(rows)}; by Date: {dict(collections.Counter(r[2] for r in rows))}")
have = {(d["family"], d["slug"]): d for d in drafts}
miss = [r for r in rows if (r[0], r[1]) not in have]
print(f"  rows with no .md in docs/findings now: {len(miss)} {miss[:10]}")
newer = [k for k in have if k not in {(r[0], r[1]) for r in rows}]
print(f"  .md files in docs/findings now with no row in the audit: {len(newer)} {newer[:10]}")
n19 = [r for r in rows if r[2] == "19 Nov"]
j19 = [r for r in n19 if (r[0], r[1]) in have and have[(r[0], r[1])]["folders"]]
print(f"  '19 Nov' rows: {len(n19)}; of them joined to a run folder here: {len(j19)}; not joined: {len(n19) - len(j19)}")
c19 = collections.Counter(have[(r[0], r[1])]["chain"] for r in n19 if (r[0], r[1]) in have)
print(f"  the chain those '19 Nov' rows' .md files name: {dict(c19)}")

print()
print("== candidates: the audit's 234 (a7.out.txt, one line a module) against the run files ==")
a7 = {}
with open(A7, encoding="utf-8") as f:
    for line in f:
        m = re.match(r"([a-z0-9_]+): (\d+) candidates", line)
        if m:
            a7[m.group(1)] = int(m.group(2))
        m = re.match(r"([a-z0-9_]+): no CANDIDATES", line)
        if m:
            a7[m.group(1)] = None
print(f"  source: {A7}; modules listed {len(a7)}; candidates summed {sum(v for v in a7.values() if v)}; modules with 'no CANDIDATES': {sorted(k for k, v in a7.items() if v is None)}")
# The folder each module's run writes: read from the module's own source, the first argument of its builder.run( call and
# its FAMILY (printed below as found), and whole_hunt.py's HUNTS (which chain each folder belongs to). Written out by hand
# here because importing a module would import the hunt and the lock.
MODULE_FOLDERS = {
    "authorities": ["authorities"], "boem502": ["boem502"], "buildout": ["generation_pipeline_buildout"], "coal": ["coal_uranium_metals"],
    "cross": ["cross_family"], "cross502": ["cross502", "cross502_util"], "datacenters": ["queues_deals_datacenters_datacenters"], "demand": ["demand"],
    "emissions": ["emissions_climate"], "events": ["events"], "ferc714": ["forecasts", "forecasts_revisions"], "fuels_carbon": ["prices_fuels"],
    "gas": ["gas"], "gas502": ["gas502"], "generation": ["generation_pipeline_mix"], "hourly930": [], "large_load": ["large_load", "large_load_size"],
    "misc502": ["misc502"], "nuclear_fleet": ["generation_pipeline_fleets"], "oil": ["oil_products_world_oil"], "oil_regional": ["oil_products_world_regional"],
    "oil_world": ["oil_products_world_world"], "oilx502": ["oilx502"], "ops502": ["ops502"], "other_us": ["other_us"], "partd": ["part_d"], "prices": ["prices"],
    "prices_markets": ["prices_markets"], "queues": ["queues_deals_datacenters_queues"], "regions": ["regions"], "retail": ["tariffs_policy_retail"],
    "rte502": ["rte502"], "seds502": ["seds502", "seds502_tariffs"], "stress": ["markets_operations"], "trade": ["trade"], "utilities861": ["utilities861"],
    "weather": ["weather"], "world_power": ["world_power"], "worldco2": ["worldco2"], "worldcoal": ["worldcoal"], "worldoil": ["worldoil"],
}
HUNT164 = ["prices", "prices_markets", "prices_fuels", "demand", "generation_pipeline_buildout", "generation_pipeline_mix", "generation_pipeline_fleets",
           "gas", "oil_products_world_oil", "oil_products_world_regional", "oil_products_world_world", "coal_uranium_metals", "emissions_climate",
           "queues_deals_datacenters_queues", "queues_deals_datacenters_datacenters", "tariffs_policy_retail", "markets_operations", "other_us", "cross_family"]
SRC = c.W2 + "/warehouse/analysis/findings/deep"
print("  each module's own lines (the evidence for the folder names):")
for m in sorted(a7):
    with open(os.path.join(SRC, m + ".py"), encoding="utf-8") as f:
        text = f.read()
    fm = re.search(r'^FAMILY = "([a-z_0-9]+)"', text, re.M)
    rn = re.search(r"builder\.run\((.*?), (?:cands|CANDIDATES|UTIL|REVISIONS)", text)
    print(f"    {m}.py: FAMILY = {fm.group(1) if fm else 'not set'}; builder.run first argument: {rn.group(1) if rn else 'no builder.run call'}; taken as {MODULE_FOLDERS[m]}")
here = set(c.folders())
print("  | module (a7) | candidates in the module's CANDIDATES (a7) | chain (whole_hunt.HUNTS) | folders its run writes | of them here | candidates with rows in those files |")
print("  |---|---|---|---|---|---|")
s164 = s502 = s502_here = 0
for m in sorted(a7):
    fs = MODULE_FOLDERS[m]
    chain = "164" if fs and all(f in HUNT164 for f in fs) else ("502" if fs else "none")
    got = [f for f in fs if f in here]
    n = sum(fam[f][2]["candidates_in_rows"] for f in got)
    print(f"  | {m} | {'none listed' if a7[m] is None else a7[m]} | {chain} | {', '.join(fs) or 'none'} | {', '.join(got) or 'none'} | {n if got else 'no run file here'} |")
    if chain == "164":
        s164 += a7[m] or 0
    if chain == "502":
        s502 += a7[m] or 0
        s502_here += n if a7[m] else 0
print(f"  a7's candidates in chain 164's modules (no run folder here): {s164}; in chain 502's modules: {s502}; sum {s164 + s502}")
print(f"  chain 164's folders (whole_hunt.HUNTS[164]) that are here: {sorted(set(HUNT164) & here)}")
print(f"  candidates with rows in the 26 family files: {sum(k[2]['candidates_in_rows'] for k in fam.values())} "
      f"(of them in the 23 five-test files: {sum(k[2]['candidates_in_rows'] for f, k in fam.items() if f not in c.EVENT_STUDIES)})")
print(f"  candidates with rows in the files of chain 502's modules that a7 counts: {s502_here} "
      "(a7 counts a module's CANDIDATES list; cross502's UTIL list, ferc714's REVISIONS list and the_rest are outside it)")
outside = fam["cross502_util"][2]["candidates_in_rows"] + fam["forecasts_revisions"][2]["candidates_in_rows"]
print(f"  of those {s502_here}, in cross502_util and forecasts_revisions (lists a7 does not count): {outside}; so of a7's {s502} candidates of chain 502's "
      f"modules, {s502_here - outside} have rows in a file here and {s502 - (s502_here - outside)} have none")
print(f"  the_rest: its file's candidates {fam['the_rest'][1].get('candidates')}; cross502_util: {fam['cross502_util'][1].get('candidates')}; "
      f"forecasts_revisions: {fam['forecasts_revisions'][1].get('candidates')}")
print(f"  authorities.json candidates {fam['authorities'][1].get('candidates')}; weather.json candidates {fam['weather'][1].get('candidates')}")

print()
print("== chain 502's drafts that join no run folder: when their own CSV says they were computed ==")
for d in drafts:
    if d["chain"] == 502 and not d["folders"]:
        with open(os.path.join(c.FINDINGS, d["family"], d["slug"] + ".csv"), encoding="utf-8") as f:
            l1, l2 = f.readline(), f.readline()
        m1 = re.search(r"candidate ([a-z0-9_]+), region ([A-Za-z0-9_]+)", l1)
        m2 = re.search(r"Computed (\S+)", l2)
        print(f"    {d['family']}/{d['slug']}: candidate {m1.group(1) if m1 else '?'}, computed {m2.group(1) if m2 else '?'}")

print()
print("== item 4: the forty of the sheet ==")
print(f"  source: {SHORT}, each '### n.' heading and its 'The chart:' line (docs/findings/<family>/<slug>.png)")
forty = []
with open(SHORT, encoding="utf-8") as f:
    n, title = None, None
    for line in f:
        m = re.match(r"### (\d+)\. (.*)", line)
        if m:
            n, title = int(m.group(1)), m.group(2).strip()
        m = re.search(r"\*\*The chart:\*\* \S*docs/findings/([a-z_0-9]+)/([a-z0-9\-]+)\.png", line)
        if m and n is not None:
            forty.append((n, title, m.group(1), m.group(2)))
            n = None
print(f"  read: {len(forty)}")
head = ("n", "docs/findings family", "slug", "chain, day", "run folder", "joined by", "candidate", "folder: claims", "tested", "passed", "drafts",
        "candidate: rows", "tested", "passed", "drafted")
print("| " + " | ".join(head) + " |")
print("|" + "---|" * len(head))
mapped, unmapped = [], []
for n, title, family, s in forty:
    d = have.get((family, s))
    if d is None:
        print(f"| {n} | {family} | {s} | no .md in docs/findings | | | | | | | | | | | |")
        unmapped.append((n, family, s, "no .md"))
        continue
    when = f"{d['chain']}, {d['day']}"
    if not d["folder"]:
        why = "no run folder here" if not d["folders"] else "more than one folder"
        print(f"| {n} | {family} | {s} | {when} | {why} | | | | | | | | | | |")
        unmapped.append((n, family, s, f"chain {when}: {why}"))
        continue
    folder = d["folder"]
    k = fam[folder][2]
    j = fam[folder][1]
    cand = None
    if d["id"] in cand_of_id:
        cand = cand_of_id[d["id"]][0]
    r = row_of.get((folder, s))
    if r is not None:
        cand = r["candidate"]
    if cand is None:
        hit = [x for x in j["results"] if x.get("draft_id") == d["id"]]
        cand = hit[0]["candidate"] if hit else None
    cr = [x for x in j["results"] if x["candidate"] == cand] if cand is not None else []
    ct = [x for x in cr if "passed" in x]
    print("| " + " | ".join(str(x) for x in (
        n, family, s, when, folder, "+".join(sorted({r[0] for r in d["routes"]})), cand if cr else f"{cand} (no rows in the family file)", k["claims_key"],
        k["tested"], k["passed_key"], k["drafts_key"], len(cr) if cr else "not held", len(ct) if cr else "not held",
        sum(1 for x in ct if x["passed"]) if cr else "not held", sum(1 for x in cr if x.get("drafted")) if cr else "not held")) + " |")
    mapped.append((n, folder, bool(cr)))
print(f"  joined to one run folder: {len(mapped)} (of them with their candidate's rows in the family file: {sum(1 for m in mapped if m[2])}); not joined: {len(unmapped)}")
for u in unmapped:
    print(f"    not joined: {u[0]}. {u[1]}/{u[2]}: {u[3]}")
print(f"  the forty by chain: {dict(collections.Counter(have[(f, s)]['chain'] for _, _, f, s in forty if (f, s) in have))}")
