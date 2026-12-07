"""d17: cold reader's recount of the reading list and its tables. Read only."""
import csv, io, os, re, sys, collections

BASE = "C:/Users/Shared/Documents/erw-w2d/docs/reviews"
DIR = BASE + "/findings-next-2026-12-07"
MD = BASE + "/findings-next-2026-12-07.md"
OPEN = BASE + "/analysis-model-audit-2026-12-07-open-items.md"
FIND = "C:/Users/Shared/Documents/erw-w2d/docs/findings"
PARTD = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd"


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    n = 0
    while lines[n].startswith("#"):
        n += 1
    rows = list(csv.DictReader(io.StringIO("\n".join(lines[n:]))))
    return n, rows


def toks(s):
    return [t for t in (s or "").split(";") if t]


nc, allrows = load(DIR + "/all_drafts.csv")
nl, lst = load(DIR + "/reading_list.csv")
print("all_drafts: comment lines", nc, "rows", len(allrows))
print("reading_list: comment lines", nl, "rows", len(lst))
forty = [r for r in allrows if r["in_forty"] == "yes"]
other = [r for r in allrows if r["in_forty"] != "yes"]
print("forty", len(forty), "other", len(other))
print("forty no flag", sum(1 for r in forty if not toks(r["flags"])), "flagged", sum(1 for r in forty if toks(r["flags"])))
print("other no flag", sum(1 for r in other if not toks(r["flags"])))

fc = collections.Counter(); oc = collections.Counter()
for r in forty:
    for t in toks(r["flags"]): fc[t] += 1
for r in other:
    for t in toks(r["flags"]): oc[t] += 1
print("\nFLAGS token: forty, other")
for t in sorted(set(fc) | set(oc)):
    print("  ", t, fc[t], oc[t])
nf = collections.Counter(); no = collections.Counter(); nli = collections.Counter()
for r in forty:
    for t in toks(r["notes"]): nf[t] += 1
for r in other:
    for t in toks(r["notes"]): no[t] += 1
for r in lst:
    for t in toks(r["notes"]): nli[t] += 1
print("\nNOTES token: forty, other, list")
for t in sorted(set(nf) | set(no) | set(nli)):
    print("  ", t, nf[t], no[t], nli[t])
print("one_observation_a_year column yes: forty", sum(1 for r in forty if r["one_observation_a_year"] == "yes"),
      "other", sum(1 for r in other if r["one_observation_a_year"] == "yes"),
      "list", sum(1 for r in lst if r["one_observation_a_year"] == "yes"))

# the list rebuilt
cand = collections.Counter(); keep = []
flagless = [r for r in other if not toks(r["flags"])]
print("\nlist flags present?", sum(1 for r in lst if toks(r["flags"])))
lslugs = [(r["family"], r["slug"]) for r in lst]
fl = set((r["family"], r["slug"]) for r in flagless)
print("list rows not among flagless others:", [s for s in lslugs if s not in fl])
cc = collections.Counter(r["candidate"] for r in lst)
print("max per candidate in list:", max(cc.values()), "candidates", len(cc))
fcand = collections.Counter(r["candidate"] for r in flagless)
print("expected list size at two a candidate:", sum(min(2, v) for v in fcand.values()))
print("known:", collections.Counter(r["known"] for r in lst))
ps = [float(r["p_trend"]) for r in lst if r["p_trend"] not in ("", None)]
print("p_trend present", len(ps), "under 0.001:", sum(1 for p in ps if p < 0.001), "under 0.05:", sum(1 for p in ps if p < 0.05), "max p", max(ps))
ys = [int(r["years"]) for r in lst if r["years"]]
print("years min max", min(ys), max(ys), "under 8:", sum(1 for y in ys if y < 8))
print("no consequence:", [(r["order"], r["slug"]) for r in lst if not r["consequence"]])
print("no rank_sum:", [(r["order"]) for r in lst if not r["rank_sum"]])
print("orders:", lst[0]["order"], "to", lst[-1]["order"], "sequential", [int(r["order"]) for r in lst] == list(range(1, len(lst) + 1)))

# section A candidates
A = [r for r in lst if r["known"].startswith("new")]
ac = set(r["candidate"] for r in A)
n_other_known = 0; n_draft_level = 0
for c in ac:
    ks = set(r["known"] for r in allrows if r["candidate"] == c)
    if any(k.startswith("known") for k in ks):
        n_other_known += 1
for r in A:
    ks = set(x["known"] for x in allrows if x["candidate"] == r["candidate"] and x["slug"] != r["slug"])
    if any(k.startswith("known") for k in ks):
        n_draft_level += 1
print("\nsection A drafts", len(A), "distinct candidates", len(ac), "candidates with a known/known in part draft elsewhere (all 549):", n_other_known, "; counted by draft:", n_draft_level)
n_l = 0
for c in ac:
    ks = set(r["known"] for r in lst if r["candidate"] == c)
    if any(k.startswith("known") for k in ks): n_l += 1
print("  same, within the list only:", n_l)
print("  A orders:", [r["order"] for r in A])
print("  A with short note:", sum(1 for r in A if "short" in toks(r["notes"])), [r["order"] for r in A if "short" in toks(r["notes"])])

# held area rows
print("\nHELD AREA rows of the list:")
for r in lst:
    if "held_area" in toks(r["notes"]):
        filled = [k for k in ("first", "last", "change", "typical_move") if r[k]]
        print("  ", r["order"], r["slug"], "| value columns filled:", filled, "| sentence:", r["sentence"][:50])
ha_all = [r for r in allrows if "held_area" in toks(r["notes"])]
print("held_area in all_drafts:", len(ha_all), "with a value column filled:", sum(1 for r in ha_all if any(r[k] for k in ("first", "last", "change", "typical_move"))),
      "with a sentence:", sum(1 for r in ha_all if not r["sentence"].startswith("(")))
# area tokens without the note
AREA = re.compile(r"(?:^|[_\-])(ny|ne|midw|cent|isne|miso|nyis|swpp|spp|nyiso|isone)(?:$|[_\-])")
WORDS = re.compile(r"New York|New England|Midwest|Central\b|MISO|NYISO|ISO-NE|ISO New England|Southwest Power Pool|\bSPP\b|Midcontinent", re.I)
print("list rows with an area token or word and no held_area note:")
for r in lst:
    if "held_area" in toks(r["notes"]): continue
    a = AREA.search(r["region"]) or AREA.search(r["slug"])
    w = WORDS.search(r["sentence"])
    if a or w:
        print("  ", r["order"], r["family"], r["slug"], "| region", r["region"], "| token", a.group(1) if a else "", "| word", w.group(0) if w else "", "| tables", r["tables"])
BAT = re.compile(r"batter|storage|stor[_\-]|bess", re.I)
print("list rows with a battery or storage word:", [(r["order"], r["slug"]) for r in lst if BAT.search(r["sentence"] + " " + r["slug"] + " " + r["candidate"] + " " + r["region"] + " " + r["tables"])])

# the md
md = open(MD, encoding="utf-8").read()
op = open(OPEN, encoding="utf-8").read()
for name, t in (("reading list md", md), ("open items md", op)):
    print("\n", name, "em dashes", t.count(chr(0x2014)), "en dashes", t.count(chr(0x2013)), "lines", t.count("\n"))
for name in ("all_drafts.csv", "reading_list.csv"):
    t = open(DIR + "/" + name, encoding="utf-8").read()
    print(" ", name, "em", t.count(chr(0x2014)), "en", t.count(chr(0x2013)))
mdl = md.split("\n")
i0 = next(i for i, l in enumerate(mdl) if l.startswith("## The list"))
i1 = next(i for i, l in enumerate(mdl) if l.startswith("## Where today"))
body = "\n".join(mdl[i0:i1])
print("battery/storage words in the list section of the md:", [(i + 1, m.group(0)) for i, l in enumerate(mdl[i0:i1], start=i0) for m in [BAT.search(l)] if m][:10])
miss = 0; shown_held = 0
for r in lst:
    s = r["sentence"]
    if "held_area" in toks(r["notes"]):
        continue
    if s not in md:
        miss += 1
        if miss <= 5: print("  sentence not in md:", r["order"], r["slug"])
print("non-held sentences missing from md:", miss)
# held entries: lines of the md that name the slug
for r in lst:
    if "held_area" in toks(r["notes"]):
        ls = [(i + 1, l) for i, l in enumerate(mdl) if r["slug"] in l]
        for i, l in ls:
            j = i  # 1-based line of heading or row
            blk = mdl[i - 1:i + 4] if l.startswith("**") else [l]
            nums = re.findall(r"\d[\d,]*\.\d+|\b\d{2,}\b", " ".join(blk))
            print("  held entry", r["order"], "md line", i, "numbers in its block:", "(count %d)" % len(nums))

# the forty table
print("\nFORTY flagged rows from all_drafts (slug | flags | years | first-last year | p):")
for r in forty:
    if toks(r["flags"]):
        held = "held_area" in toks(r["notes"])
        print("  ", r["slug"], "|", r["flags"], "|", r["years"], r["first_year"], r["last_year"], "|", r["p_trend"] if not held else "(held area: p not printed here)")

# rerun results
print("\nRERUN RESULTS")
tot = collections.Counter()
for path in (DIR + "/working/d9_result.csv", PARTD + "/d13_result_public.csv", PARTD + "/d16_result.csv"):
    n, rows = load(path)
    print(os.path.basename(path), "comment lines", n, "rows", len(rows))
    if rows:
        cols = list(rows[0].keys())
        print("  columns:", cols)
        for c in cols:
            vals = collections.Counter(r[c] for r in rows)
            if len(vals) <= 6:
                print("   ", c, dict(vals))
    tot[path] = len(rows)
    globals().setdefault("RES", []).extend([(os.path.basename(path), r) for r in rows])
print("rows in the three:", len(RES))
keys = collections.Counter(r.get("slug") or r.get("draft") for _, r in RES)
print("distinct drafts:", len(keys), "repeated:", [k for k, v in keys.items() if v > 1][:5])
lset = set(r["slug"] for r in lst)
def slug_of(r):
    for k in ("slug", "draft"):
        if r.get(k):
            return r[k].split("/")[-1].strip("`")
    return ""
rs = collections.Counter(slug_of(r) for _, r in RES)
print("list slugs with no result row:", [s for s in lset if s not in rs][:10], "| result rows not in the list:", [s for s in rs if s not in lset][:10])
