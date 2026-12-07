"""d10 (cold reader): the nine 'new as far as found' entries of the review file, each from its own draft files, with
the verdicts the draft audit gave the same candidate's other regions; the event drafts as the checks read them."""
import csv
import io
import re
import statistics

R = "C:/Users/Shared/Documents/erw-w2d/"
D = R + "docs/reviews/findings-next-2026-12-07/"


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
    return [(int(float(r["year"])), float(r["value"]), r.get("n_observations"), r.get("full_year")) for r in csv.DictReader(lines[k:])], lines[:k]


allr = table(D + "all_drafts.csv")
lst = table(D + "reading_list.csv")
NINE = ["gas-heat-rate-hr-gas-fl", "util-industrial-u861-12341-ia", "ghg-power-state-ghgpp-al", "hosting-jobs-jobs518-ca",
        "util-commercial-price-u861-13756-in", "util-commercial-price-u861-15500-wa", "request-size-us-type-wind-size",
        "coal-stocks-dec-cst-oh", "da-above-rt-share-ercot-lz-south"]
by = {r["slug"]: r for r in allr}
for s in NINE:
    r = by[s]
    base = R + f"docs/findings/{r['family']}/{s}"
    rows, head = yearly(base + ".csv")
    print("=" * 100)
    print(s, "| chain", r["chain"], "| candidate", r["candidate"], "| known:", r["known"], "| flags:", r["flags"], "| notes:", r.get("notes"), "| in list:", any(x["slug"] == s for x in lst))
    for h in head:
        print("   ", h[:330])
    print("    rows:", " ".join(f"{y}:{v:.4g}({n},{f})" for y, v, n, f in rows))
    fy, ly = int(r["first_year"]), int(r["last_year"])
    full = [(y, v) for y, v, n, f in rows if str(f).strip() in ("1", "1.0") and fy <= y <= ly]
    vs = [v for _, v in full]
    ch = vs[-1] - vs[0]
    d = [b - a for a, b in zip(vs, vs[1:])]
    big = max(range(len(d)), key=lambda i: abs(d[i]))
    hi = max(full, key=lambda t: t[1])
    lo = min(full, key=lambda t: t[1])
    print(f"    change {ch:.4g}; largest one-year move {d[big]:.4g} into {full[big + 1][0]} = {100 * d[big] / ch:.1f} percent of the change; last move {d[-1]:.4g} = {100 * d[-1] / ch:.1f} percent; first move {d[0]:.4g} = {100 * d[0] / ch:.1f} percent")
    print(f"    highest {hi[1]:.4g} in {hi[0]}, lowest {lo[1]:.4g} in {lo[0]}; zero moves {sum(1 for x in d if x == 0)} of {len(d)}; moves against the change {sum(1 for x in d if x * ch < 0)} of {len(d)}; shape {r['shape']} {r['break_year']}; zero_moves col {r['zero_moves']}")
    half = next((y for y, v in full if abs(v - vs[0]) >= abs(ch) / 2 and (v - vs[0]) * ch > 0), None)
    print("    first year at which half the change is reached:", half)
    text = io.open(base + ".md", encoding="utf-8").read()
    m = re.search(r"\*\*Its limits\.\*\* (.*)", text)
    print("    limits:", (m.group(1) if m else "none")[:900])
    sib = [x for x in allr if x["candidate"] == r["candidate"]]
    c = {}
    for x in sib:
        c[x["known"]] = c.get(x["known"], 0) + 1
    print("    same candidate, draft audit's verdicts:", c, "| listed siblings:", [(x["order"], x["slug"], x["known"]) for x in lst if x["candidate"] == r["candidate"]])

print("=" * 100)
print("MidAmerican (u861-12341-ia): industrial, total and any other class drafted, by year")
for x in allr:
    if "12341" in x["slug"]:
        rows, _ = yearly(R + f"docs/findings/{x['family']}/{x['slug']}.csv")
        print("   ", x["slug"], "| known", x["known"], "| flags", x["flags"], "|", " ".join(f"{y}:{v:.3f}" for y, v, n, f in rows))
print("utility price drafts of the two utilities, other classes:")
for x in allr:
    if "13756" in x["slug"] or "15500" in x["slug"]:
        rows, _ = yearly(R + f"docs/findings/{x['family']}/{x['slug']}.csv")
        print("   ", x["slug"], "| known", x["known"], "| flags", x["flags"], "|", " ".join(f"{y}:{v:.4g}({n})" for y, v, n, f in rows))

print("=" * 100)
print("event and large-load drafts as the checks read them (all_drafts.csv)")
for x in allr:
    if x["family"] in ("events", "large_load"):
        inl = [y["order"] for y in lst if y["slug"] == x["slug"]]
        print("   ", x["family"] + "/" + x["slug"], "| in_forty", x["in_forty"], "| years", x["years"], x["first_year"], x["last_year"], "| strength", x["strength"], "| p", x["p_trend"], "| shape", x["shape"], "| flags", x["flags"], "| notes", x.get("notes"), "| list order", inl)
ev = [x for x in lst if x["family"] in ("events", "large_load")]
for x in ev:
    rows, head = yearly(R + f"docs/findings/{x['family']}/{x['slug']}.csv")
    print("   listed event draft", x["order"], x["slug"])
    print("      sentence:", x["sentence"][:400])
    for h in head[:4]:
        print("     ", h[:300])
    print("      rows:", " ".join(f"{y}:{v:.5g}({n},{f})" for y, v, n, f in rows))
print("listed 'new as far as found' in the regenerated list:", [(x["order"], x["family"] + "/" + x["slug"], x["years"], x["notes"] if "notes" in x else "") for x in lst if x["known"] == "new as far as found"])
print("listed by family:", {f: sum(1 for x in lst if x["family"] == f) for f in sorted({x["family"] for x in lst})})
print("held words in the regenerated list's sentences and slugs:", [(x["order"], x["slug"]) for x in lst if re.search(r"ISO New England|ISO-NE|\bISNE\b|NYISO|\bNYIS\b|New York|New England|\bMISO\b|Midcontinent|\bSPP\b|\bSWPP\b|Southwest Power Pool|batter|storage|\bBESS\b", x["sentence"] + " " + x["slug"] + " " + x["region"], re.I)])
print("regions of the listed EIA-930 pair and sub-area drafts:", [(x["order"], x["slug"], x["region"]) for x in lst if x["family"] in ("trade", "authorities") or "sub-" in x["slug"]])
