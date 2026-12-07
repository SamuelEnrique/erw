"""d10 (cold reader): recount of findings-next-2026-12-07.md from all_drafts.csv and reading_list.csv, and each listed
draft against its own files under docs/findings. Reads only; prints only."""
import csv
import io
import re
import statistics
import sys

from scipy import stats

R = "C:/Users/Shared/Documents/erw-w2d/"
D = R + "docs/reviews/findings-next-2026-12-07/"
MD = R + "docs/reviews/findings-next-2026-12-07.md"


def table(path):
    lines = io.open(path, encoding="utf-8", newline="").read().splitlines()
    k = 0
    while lines[k].startswith("#"):
        k += 1
    return list(csv.DictReader(lines[k:]))


def yearly(path):
    lines = io.open(path, encoding="utf-8", newline="").read().splitlines()
    k = 0
    while lines[k].startswith("#"):
        k += 1
    out = []
    for r in csv.DictReader(lines[k:]):
        out.append((int(float(r["year"])), float(r["value"]), r.get("n_observations"), str(r.get("full_year", "1")).strip() in ("1", "1.0", "True", "true")))
    return out, lines[:k]


allr = table(D + "all_drafts.csv")
lst = table(D + "reading_list.csv")
md = io.open(MD, encoding="utf-8").read()
print("A. all_drafts rows", len(allr), "columns", list(allr[0].keys()))
forty = [r for r in allr if r["in_forty"] == "yes"]
rest = [r for r in allr if r["in_forty"] == "no"]
print("forty", len(forty), "no flag", sum(1 for r in forty if not r["flags"]), "| rest", len(rest), "no flag", sum(1 for r in rest if not r["flags"]))
keys = {}
for r in allr:
    for k in r["flags"].split(";"):
        if k:
            a = keys.setdefault(k, [0, 0])
            a[0 if r["in_forty"] == "yes" else 1] += 1
for k, v in sorted(keys.items()):
    print("  flag", k, "forty", v[0], "rest", v[1])
print("rest with flags exactly 'short':", sum(1 for r in rest if r["flags"] == "short"), "| forty exactly 'short':", sum(1 for r in forty if r["flags"] == "short"))
print("one_observation_a_year yes, all:", sum(1 for r in allr if r["one_observation_a_year"] == "yes"), "listed:", sum(1 for r in lst if r["one_observation_a_year"] == "yes"))
print("chain, all:", {c: sum(1 for r in allr if r["chain"] == c) for c in sorted({r["chain"] for r in allr})})
print("forty rows with flags:")
for r in forty:
    if r["flags"]:
        print("   ", r["family"] + "/" + r["slug"], "|", r["flags"], "| years", r["years"], r["first_year"], r["last_year"], "| p", r["p_trend"], "| cand", r["candidate"])
print("forty event or no-year drafts:")
for r in forty:
    if r["family"] in ("events", "large_load"):
        print("   ", r["family"] + "/" + r["slug"], "| flags", r["flags"], "| years", r["years"], r["first_year"], r["last_year"], "| p", r["p_trend"])

print()
print("B. reading_list rows", len(lst))
print("known:", {c: sum(1 for r in lst if r["known"] == c) for c in sorted({r["known"] for r in lst})})
print("chain, listed:", {c: sum(1 for r in lst if r["chain"] == c) for c in sorted({r["chain"] for r in lst})})
print("p_trend < 0.001:", sum(1 for r in lst if float(r["p_trend"]) < 0.001), "| p >= 0.001:", [(r["order"], r["p_trend"]) for r in lst if float(r["p_trend"]) >= 0.001])
print("years min", min(int(r["years"]) for r in lst), "max", max(int(r["years"]) for r in lst))
print("listed with any flag text:", [(r["order"], r["flags"]) for r in lst if r["flags"]])
# the selection rule
clean = [r for r in rest if not r["flags"]]
clean.sort(key=lambda r: (-(int(r["rank_sum"]) if r["rank_sum"] else 0), -float(r["strength"] or 0), r["draft_id"]))
seen, kept = {}, []
for r in clean:
    seen[r["candidate"]] = seen.get(r["candidate"], 0) + 1
    if seen[r["candidate"]] <= 2:
        kept.append(r)
print("rule re-applied: clean", len(clean), "kept", len(kept), "same ids in same order as reading_list:", [r["draft_id"] for r in kept] == [r["draft_id"] for r in lst])
print("clean drafts with blank rank_sum:", sum(1 for r in clean if not r["rank_sum"]), "| listed with blank rank_sum:", sum(1 for r in lst if not r["rank_sum"]))
print("listed rank_sum values:", {c: sum(1 for r in lst if r["rank_sum"] == c) for c in sorted({r["rank_sum"] for r in lst})})
HELD = re.compile(r"ISO New England|ISO-NE|\bISNE\b|NYISO|\bNYIS\b|New York|New England|\bMISO\b|Midcontinent|\bSPP\b|\bSWPP\b|Southwest Power Pool", re.I)
BATT = re.compile(r"batter|storage|\bBESS\b|\bstor", re.I)
PJM = re.compile(r"\bPJM\b", re.I)
# the list part of the review file only
i0 = md.index("## The list")
i1 = md.index("## Where today's table differs")
part = md[i0:i1]
for name, rx in (("held", HELD), ("battery/storage", BATT), ("pjm", PJM)):
    hits = [(m.group(0), part[max(0, m.start() - 60): m.end() + 40].replace("\n", " ")) for m in rx.finditer(part)]
    print("words in the list section,", name, ":", len(hits))
    for h in hits[:8]:
        print("    ", h)
whole = [(m.group(0), md[max(0, m.start() - 50): m.end() + 30].replace("\n", " ")) for m in HELD.finditer(md)]
print("held words in the whole review file:", len(whole))
for h in whole:
    print("    ", h)
print("dash characters in the review file:", sum(md.count(c) for c in (chr(0x2014), chr(0x2013))))

print()
print("C. each listed draft against its own files")
inv = list(csv.DictReader(io.open(R + "docs/reviews/findings-audit-2026-11-19/inventory.csv", encoding="utf-8", newline="")))
slugs = [r["slug"] for r in inv]
print("inventory rows", len(inv), "distinct slugs", len(set(slugs)), "distinct family/slug", len({(r["family"], r["slug"]) for r in inv}))
bad = 0
for r in lst:
    base = R + f"docs/findings/{r['family']}/{r['slug']}"
    text = io.open(base + ".md", encoding="utf-8").read()
    m = re.search(r"\*\*The finding\.\*\* (.*)", text)
    sent = m.group(1).strip() if m else ""
    rows, head = yearly(base + ".csv")
    fy, ly = int(r["first_year"]), int(r["last_year"])
    full = [(y, v) for y, v, n, f in rows if f and fy <= y <= ly]
    ys, vs = [y for y, _ in full], [v for _, v in full]
    diffs = [abs(b - a) for a, b in zip(vs, vs[1:])]
    tm = 1.4826 * statistics.median(diffs)
    strength = abs(vs[-1] - vs[0]) / tm if tm > 0 else None
    p = stats.linregress(ys, vs).pvalue
    probs = []
    if sent != r["sentence"]:
        probs.append("sentence differs from the draft's .md")
    if r["sentence"] not in md:
        probs.append("sentence not in the review file")
    if len(full) != int(r["years"]):
        probs.append(f"years {len(full)} vs {r['years']}")
    if strength is None or abs(strength - float(r["strength"])) > 1e-4:
        probs.append(f"strength {strength} vs {r['strength']}")
    if abs(p - float(r["p_trend"])) > 1e-6:
        probs.append(f"p {p} vs {r['p_trend']}")
    if ys[0] != fy or ys[-1] != ly:
        probs.append("ends not full years")
    nonfull_after = [y for y, v, n, f in rows if y > ly]
    if probs:
        bad += 1
        print("   order", r["order"], r["slug"], probs)
print("listed drafts with any difference:", bad, "of", len(lst))

# the printed values in the review file: full entries
print()
print("D. the review file's printed lines against the csv values (entries written in full)")
ent = re.findall(r"\*\*(\d+)\. .*?\*\* \(`([a-z_0-9]+)/([a-z0-9-]+)`, `(scan-deep-[0-9a-f]+)`\)\n\n- (.*?)\n- By year: (.*?)\n- Table `(.*?)`; (\d+) full years; ([\d.,]+) typical yearly moves; straight line's p (under 0\.001|0\.\d+)", part)
print("full entries parsed:", len(ent))
byid = {r["draft_id"]: r for r in lst}


def num(v):
    a = abs(v)
    if a >= 1000:
        return f"{v:,.0f}"
    if a >= 100:
        return f"{v:.1f}"
    if a >= 1:
        return f"{v:.2f}"
    return f"{v:.3g}"


nb = 0
for order, fam, slug, did, sent, by, tab, years, moves, p in ent:
    r = byid[did]
    rows, _ = yearly(R + f"docs/findings/{fam}/{slug}.csv")
    fy, ly = int(r["first_year"]), int(r["last_year"])
    full = [(y, v) for y, v, n, f in rows if f and fy <= y <= ly]
    keep = full if len(full) <= 12 else [f for i, f in enumerate(full) if i == 0 or i == len(full) - 1 or f[0] % 5 == 0]
    mine = ", ".join(f"{a}: {num(v)}" for a, v in keep)
    pr = []
    if order != r["order"]:
        pr.append("order")
    if sent != r["sentence"]:
        pr.append("sentence")
    if mine != by.rstrip("."):
        pr.append(f"by year: file '{by}' mine '{mine}'")
    if int(years) != len(full):
        pr.append("years")
    if f"{float(r['strength']):.1f}" != moves:
        pr.append(f"moves {moves} vs {r['strength']}")
    pt = float(r["p_trend"])
    want = "under 0.001" if pt < 0.001 else f"{pt:.3f}"
    if want != p:
        pr.append(f"p '{p}' vs {pt}")
    if tab != r["tables"].replace(";", "`, `") and tab != r["tables"]:
        pr.append(f"table {tab} vs {r['tables']}")
    if pr:
        nb += 1
        print("   ", order, slug, pr)
print("full entries with a difference:", nb)
# the rows
rowsmd = re.findall(r"^\| (\d+) \| `([a-z_0-9]+)/([a-z0-9-]+)` \| (.*?) \| (\d+) \| ([\d.,]+) \| (.*?) \| (.*?) \|$", part, re.M)
print("row entries parsed:", len(rowsmd), "| full + rows:", len(ent) + len(rowsmd))
nb = 0
bysl = {(r["family"], r["slug"]): r for r in lst}
for order, fam, slug, sent, years, moves, p, today in rowsmd:
    r = bysl[(fam, slug)]
    pr = []
    if order != r["order"]:
        pr.append("order")
    if sent != r["sentence"]:
        pr.append("sentence")
    if years != r["years"]:
        pr.append("years")
    if f"{float(r['strength']):.1f}" != moves:
        pr.append(f"moves {moves} vs {r['strength']}")
    pt = float(r["p_trend"])
    want = "under 0.001" if pt < 0.001 else f"{pt:.3f}"
    if want != p:
        pr.append(f"p '{p}' vs {pt}")
    if pr:
        nb += 1
        print("   ", order, slug, pr)
print("row entries with a difference:", nb)
print("orders seen:", sorted(int(o[0]) for o in ent) + sorted(int(o[0]) for o in rowsmd) == sorted(sorted(int(o[0]) for o in ent) + sorted(int(o[0]) for o in rowsmd)), "count distinct", len({int(o[0]) for o in ent} | {int(o[0]) for o in rowsmd}))
sys.stdout.flush()
