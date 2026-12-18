"""Chain 940 (session 26023, C940-496): every verdict settled by hand that cites a review item (C940-N) cites one
that exists, and the item names the row's company or figure. Reads docs/state/c940/settled_verdicts.csv,
settled_dropped.csv and docs/reviews/review-2026-12-17-large-load.md. No request, no model; writes nothing.
    python -I runs/c940/probe_ids/hand_cites.py"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
REV = open("docs/reviews/review-2026-12-17-large-load.md", encoding="utf-8").read()
# an item starts at a list line whose bold opening names it: "- **C940-N," or "- **C940-N "
starts = [(m.group(1), m.start()) for m in re.finditer(r"^- \*\*C940-(\d+)[ ,:]", REV, re.M)]
items = {}
for i, (n, a) in enumerate(starts):
    b = starts[i + 1][1] if i + 1 < len(starts) else len(REV)
    items.setdefault(n, REV[a:b])
# a few companies are named in the review otherwise than by slug
NAMES = {"brighthorizon": ["Black Hills", "Bright Horizon"], "sempra": ["Sempra", "Oncor"], "cenhud": ["Fortis", "Central Hudson"],
         "pge": ["PG&E"], "txnm": ["TXNM", "PNM", "TNMP"], "nextera": ["NextEra", "FPL"], "dominion": ["Dominion"],
         "firstenergy": ["FirstEnergy"], "centerpoint": ["CenterPoint"], "northwestern": ["NorthWestern"], "pseg": ["PSE&G", "PSEG"],
         "coned": ["ConEd", "Con Edison", "CECONY"], "aes": ["AES"], "wec": ["WEC", "Wisconsin"], "cms": ["CMS", "Consumers"],
         "dte": ["DTE"], "ppl": ["PPL"], "alliant": ["Alliant"], "exelon": ["Exelon", "ComEd"], "ameren": ["Ameren"]}


def names(slug):
    return NAMES.get(slug, [slug.upper(), slug.capitalize()])


def mw_words(mw):
    try:
        v = float(mw)
    except ValueError:
        return []
    out = [f"{int(v):,} MW", f"{int(v)} MW"]
    g = v / 1000
    out.append((f"{g:g} GW"))
    return out


rows = []
for f, key in (("docs/state/c940/settled_verdicts.csv", "event_id"), ("docs/state/c940/settled_dropped.csv", "sha1")):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if "by hand" in r["basis"]:
            rows.append((f.split("/")[-1], r[key][:16], r.get("slug", ""), r.get("filed", ""), r.get("mw", ""), r["verdict"], r["basis"]))
n_cite = n_missing = n_unnamed = 0
no_cite = 0
for src, k, slug, filed, mw, verdict, basis in rows:
    cites = re.findall(r"C940-(\d+)", basis)
    if not cites:
        no_cite += 1
        continue
    for c in cites:
        n_cite += 1
        it = items.get(c)
        if it is None:
            n_missing += 1
            print(f"MISSING  {src} {k} {slug} {filed} cites C940-{c}, no such item in the review")
            continue
        if not any(nm in it for nm in names(slug)):
            n_unnamed += 1
            print(f"UNNAMED  {src} {k} {slug} {filed} mw={mw} {verdict}: C940-{c} does not name {names(slug)}; basis: {basis[:140]}")
print(f"hand-settled verdicts: {len(rows)}; citing a C940 item: {len(rows) - no_cite}; citations {n_cite}; "
      f"to an item not in the review {n_missing}; to an item not naming the company {n_unnamed}; items in the review {len(items)}")
