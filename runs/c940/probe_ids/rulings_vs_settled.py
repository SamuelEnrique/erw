"""Chain 940 (session 26023, C940-455): settled verdicts against the review's own rulings. C940-454 found two rows
settled right by eye reads that agreed, though two earlier items had called the same figure of the same day a Known
limit. For each row settled right, this looks in the review for a sentence that names the row's figure (the value as
written with its unit, in any spelling) and its date (as "4 February 2026"), and the words "Known limit"; for each row
settled a Known limit or not sure, a sentence that names its figure and date and calls it "right". Each hit is printed
with the sentence, to be read by hand: a hit is a place to look, not a verdict. Reads only; no request, no model.
    python -I runs/c940/probe_ids/rulings_vs_settled.py TABLE_DIR > runs/c940/probe_ids/rulings_vs_settled138.out
With --bullet, the unit searched is a whole bullet line, not a sentence: a ruling's "Known limits" can stand in another
sentence of its bullet than the figure and date (C940-188), at the cost of more hits that are another figure's."""
import collections, csv, datetime, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
BULLET = "--bullet" in sys.argv[2:]
review = open("docs/reviews/review-2026-12-17-large-load.md", encoding="utf-8").read()
cut = review.find("\n## Known limits")
body = review[:cut] if cut > 0 else review  # the items, not the list itself
item, items = None, []
for ln in body.splitlines():
    m = re.match(r"- \*\*(C940-\d+)", ln)
    if m:
        item = m.group(1)
    for sent in ([ln] if BULLET else re.split(r"(?<=[.;])\s+(?=[A-Z(\"])", ln)):
        items.append((item, sent))
tab = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
S = list(csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8")))
UNIT = {"mw": r"(?:MW|MWs|megawatts?)", "gw": r"(?:GW|GWs|gigawatts?)"}

def fig_re(r):
    v = (r.get("x_value_as_written") or "").strip()
    u = (r.get("x_unit_as_written") or "").strip().lower()
    u = "gw" if u.startswith("g") else "mw" if u.startswith("m") else ""
    if not v or not u:
        return None
    v = re.escape(v).replace(",", ",?")
    return re.compile(r"(?<![\d.,])~?" + v + r"\+?\s?" + UNIT[u] + r"\b")

def day(d):
    x = datetime.date.fromisoformat(d[:10])
    return f"{x.day} {x.strftime('%B')} {x.year}"

hits, counts = [], collections.Counter()
for s in S:
    r = tab.get(s["event_id"])
    if r is None:
        counts["row not in table"] += 1
        continue
    fr = fig_re(r)
    if fr is None:
        counts["no figure as written"] += 1
        continue
    dd = day(r["event_date"])
    want = "known limit" if s["verdict"] == "right" else "right"
    for it, sent in items:
        if dd not in sent or not fr.search(sent):
            continue
        low = sent.lower()
        if want == "known limit" and "known limit" in low:
            hits.append((s, r, it, sent))
        elif want == "right" and re.search(r"\b(is|are|stays?|reads?|read|holds?)\s+right\b|\bright\b[,:]", low) and "known limit" not in low:
            hits.append((s, r, it, sent))
    counts["rows looked at"] += 1
print("rows:", dict(counts))
by = collections.Counter(s["verdict"] for s, _, _, _ in hits)
print("hits (a row and a sentence):", len(hits), dict(by))
seen = set()
for s, r, it, sent in sorted(hits, key=lambda h: (h[0]["verdict"], h[1]["x_slug"], h[1]["event_date"])):
    k = (s["event_id"], it)
    if k in seen:
        continue
    seen.add(k)
    print(f"\n{s['event_id']} {r['x_slug']} {r['event_date'][:10]} {r.get('x_value_as_written')} {r.get('x_unit_as_written')} settled {s['verdict']} ({s['basis'][:90]})")
    print(f"   {it}: {sent[:420]}")
