"""Chain 940 (session 26023, C940-455): narrows rulings_vs_settled.py --bullet's hits to those where the row's figure,
its date and the ruling's words stand within 300 characters of one another: for a row settled right, "Known limit";
for a row settled a Known limit or not sure, "right" with neither "Known limit" nor "listed" in that window. Prints each
row once, with the first such window, to be read by hand. Reads only; no request, no model.
    python -I runs/c940/probe_ids/rulings_vs_settled_near.py runs/c940/probe_ids/rulings_vs_settled138_bullet.out"""
import collections, datetime, re, sys
sys.stdout.reconfigure(encoding="utf-8")
blocks = open(sys.argv[1], encoding="utf-8").read().split("\n\n")[1:]
rows = collections.defaultdict(list)
for b in blocks:
    h, _, t = b.strip().partition("\n")
    if h.startswith("c925"):
        rows[h].append(t.strip())
out = {"right": [], "other": []}
for h, ts in sorted(rows.items()):
    eid, slug, date, val = h.split()[:4]
    x = datetime.date.fromisoformat(date)
    dd = f"{x.day} {x.strftime('%B')} {x.year}"
    fig = re.compile(r"(?<![\d.,])~?" + re.escape(val).replace(",", ",?") + r"\+?\s?(?:MW|MWs|megawatts?|GW|GWs|gigawatts?)\b")
    right = " settled right " in h
    hit = None
    for t in ts:
        for m in fig.finditer(t):
            w = t[max(0, m.start() - 300):m.end() + 300]
            if dd not in w:
                continue
            if right and "Known limit" in w:
                hit = (t[:10], w)
            elif not right and re.search(r"\bright\b", w) and "Known limit" not in w and "listed" not in w:
                hit = (t[:10], w)
            if hit:
                break
        if hit:
            break
    if hit:
        out["right" if right else "other"].append((h, hit))
for k, label in (("right", "rows settled right, a window naming a Known limit"), ("other", "rows settled a Known limit or not sure, a window calling it right")):
    print(f"{label}: {len(out[k])}")
    for h, (it, w) in out[k]:
        print(f"  {h[:120]}\n     {it.strip()} {w[:560]}")
    print()
