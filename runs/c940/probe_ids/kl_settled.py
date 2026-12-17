"""Chain 940 (session 26023, C940-360): each settled Known-limits row of a table against the review's Known limits
section. For every row settled "known limits", is its figure (the value as written with its unit, commas and spaces
dropped, MW and GW in any spelling) named in the section, and is its company named there? Rows whose figure the
section does not name are printed with their basis, so each is either a kind the section describes in words or a
verdict the list does not hold. Reads only; no request, no model.
    python -I runs/c940/probe_ids/kl_settled.py TABLE_DIR"""
import collections, csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = sys.argv[1]
s = open("docs/reviews/review-2026-12-17-large-load.md", encoding="utf-8").read()
i = s.index("\n## Known limits")
j = s.find("\n## ", i + 5)
kl = s[i:j if j > 0 else len(s)]
UNIT = {"mw": "mw", "mws": "mw", "megawatt": "mw", "megawatts": "mw", "gw": "gw", "gws": "gw", "gigawatt": "gw", "gigawatts": "gw"}
FIG = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*(megawatts?|gigawatts?|mws?|gws?)\b", re.I)
held = {(m.group(1).replace(",", ""), UNIT[m.group(2).lower()]) for m in FIG.finditer(kl)}
low = kl.lower()
rows = {r["event_id"]: r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))}
S = [r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8")) if r["verdict"] == "known limits"]
NAME = {"aep": "aep", "brighthorizon": "black hills", "centerpoint": "centerpoint", "cms": "cms", "dominion": "dominion", "dte": "dte",
        "evergy": "evergy", "firstenergy": "firstenergy", "nextera": "nextera", "northwestern": "northwestern", "sempra": "oncor",
        "wec": "wec", "aes": "aes", "pge": "pg&e", "ppl": "ppl", "exelon": "exelon", "alliant": "alliant", "ameren": "ameren",
        "mdu": "mdu", "xcel": "xcel", "pinnacle": "aps", "idacorp": "idaho power", "tep": "tep", "avista": "avista", "cleco": "cleco"}
c = collections.Counter()
out = collections.defaultdict(list)
for v in S:
    r = rows.get(v["event_id"])
    if not r:
        c["row not in the table"] += 1
        continue
    fig = (r["x_value_as_written"].replace(",", ""), UNIT.get(r["x_unit_as_written"].lower(), r["x_unit_as_written"].lower()))
    co = NAME.get(r["x_slug"], r["x_slug"]) in low
    key = "figure named" if fig in held else ("company named, figure not" if co else "neither named")
    c[key] += 1
    if key != "figure named":
        out[key].append(f"   {r['x_slug']:12s} {r['event_date']} {fig[0]} {fig[1]:3s} {r['status']:16s} {r['x_state']:3s} | {v['basis'][:150]}")
print(f"settled Known-limits rows: {len(S)}; {dict(c)}")
for k in ("company named, figure not", "neither named"):
    print(f"\n{k}: {len(out[k])}")
    for ln in sorted(out[k]):
        print(ln)
