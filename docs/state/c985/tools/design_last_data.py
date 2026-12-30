"""Chain 985 (sessions 33061 to 33064): the figures of the problem set, the tour stop and the demos, from the site's own page files and from two files other
directions already use (earn.json, datacenter.json, next.json). No request is made and no figure is typed.
  python docs/state/c985/tools/design_last_data.py [output folder]     default site/data/design985; writes last.json"""
import datetime as dt, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..")); D = os.path.join(ROOT, "site", "data"); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "design985")
def read(p): return json.load(open(os.path.join(D, p), encoding="utf-8"))
# the set "Know your grid", the edition of 21 November 2026: words as the sheet has them, every figure as its text part
e = read("problem_editions/2026-11-21.json"); s = next(x for x in e["sets"] if x["slug"] == "know-your-grid")
part = lambda x: [p if isinstance(p, str) else [p["v"], p["u"]] for p in x]
sheet = {"edition": e["date"], "title": s["title"], "slug": s["slug"], "questions": [{"id": q["id"], "tables": q["tables"], "q": q["q"], "answer": part(q["answer"]), "why": q["why"]} for q in s["questions"]]}
# thirteen regions: what made their power, January to December, each month the newest one the file holds (some regions miss months)
R = {"CAL": "California", "CAR": "the Carolinas", "CENT": "the Central Plains", "FLA": "Florida", "MIDA": "the Mid-Atlantic", "MIDW": "the Midwest", "NE": "New England", "NW": "the Northwest", "NY": "New York", "SE": "the Southeast", "SW": "the Southwest", "TEN": "Tennessee", "TEX": "Texas"}
have = {f[:-5].lower(): f for f in os.listdir(os.path.join(D, "regions", "mix"))}; print("mix files", sorted(have)); reg = {}
for k, n in R.items():
    f = have.get(k.lower())
    if not f: print("no mix file", k); continue
    j = read("regions/mix/" + f); ms = sorted({m[5:]: m for m in sorted(j["months"])}.values()); tot = {}
    for m in ms:
        for a, v in j["months"][m].items():
            if a.endswith("_mwh") and isinstance(v, (int, float)): tot[a[:-4]] = tot.get(a[:-4], 0) + v
    srcs = [x for x in j["sources"] if x in tot]; all_ = sum(tot[x] for x in srcs); reg[k] = {"from": ms[0], "to": ms[-1], "twh": round(all_ / 1e6, 1), "share": {x: round(100 * tot[x] / all_, 1) for x in srcs}}; print(k, ms[0], ms[-1], reg[k]["twh"], max(reg[k]["share"].items(), key=lambda q: q[1]), {a: round(v / 1e6, 1) for a, v in tot.items() if a not in srcs})
t = read("regions/trade_matrix.json"); y = 2025; pairs = [[(p["b"] if p["a"] == "TEN" else p["a"]), round((p["mean_mwh"] if p["a"] == "TEN" else -p["mean_mwh"]) / 1e6, 2), p["months_held"]] for p in t["region_pairs"] if "TEN" in (p["a"], p["b"]) and p["a"] != p["b"] and p["year"] == y and p["mean_mwh"] is not None]
seen = {}
for a, v, m in pairs: seen.setdefault(a, []).append((v, m))
print("Tennessee trade", y, seen); trade = sorted([[a, v[0][0]] for a, v in seen.items()], key=lambda q: q[1])
# the three demos
b = read("design985/earn.json")["battery"]; bat = {k: {"from": v["months"][-12][0], "to": v["months"][-1][0], "usd": round(sum(m[1] + m[2] for m in v["months"][-12:]), 1)} for k, v in b.items()}; print(bat)
nx = read("design985/next.json"); W = nx["net"]["CISO"]["with"]; n = len(next(iter(W.values()))); start = nx["hours"][0]; print("next keys", list(nx), start, n)
hrs = [sum(v[i] for v in W.values() if v[i] is not None) for i in range(n)]
dc = read("design985/datacenter.json"); off = {k: dc["grids"][k]["off"][:51] for k in dc["grids"]}
json.dump({"_about": "Written by docs/state/c985/tools/design_last_data.py", "sheet": sheet, "names": R, "regions": reg, "trade": {"year": y, "with": trade}, "demos": {"battery": bat, "net": {"from": start, "mw": hrs}, "off": {"step": dc["step"], "from": dc["grids"]["ercot"]["from"], "to": dc["grids"]["ercot"]["to"], "grids": off}}}, open(os.path.join(OUT, "last.json"), "w", encoding="utf-8", newline="\n"), separators=(",", ":"), ensure_ascii=False); print("last.json", os.path.getsize(os.path.join(OUT, "last.json")))
