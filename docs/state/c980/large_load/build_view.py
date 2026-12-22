"""Chain 980, Parts B and E: the two data files the Datacenters grid view needs from large_load_utility_filings.
  python -I build_view.py <table> <outdir> <folder of lines_980.csv and parts_980.csv, kept beside the internal table>
Writes utility_filings.json (the shown lines by grid, and every figure row, the 47 not-sure ones marked) and gigawatt.json
(who has signed a gigawatt or more). Stops, exit 1, when a line breaks a rule. No request; no figure is added to another."""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); T, OUT, IN = sys.argv[1:4]
STAGES = ["asked", "in study", "under agreement", "in service"]
GRID = {"ERCOT": "ercot", "CISO": "caiso", "PJM": "pjm", "MISO": "miso", "NYIS": "nyiso", "ISNE": "isone", "SPP": "spp", "SWPP": "spp"}
Q = {"northwestern": "Not sure: a development agreement is not an agreement for service. NorthWestern says it is still working on the agreements for service.",
     "nextera": "Not sure: the 16.5 GW looks like the power plants to be built, not the load.",
     "aes": "Not sure: the filing does not say whose load this supply is for."}
def rd(p):
    L = [l for l in open(p, encoding="utf-8")]; i = next(k for k, l in enumerate(L) if l[0] != "#"); return list(csv.DictReader(L[i:]))
rows = [r for r in rd(T)]; fig = [r for r in rows if r["mw"]]; by = {r["event_id"]: r for r in fig}
verdict = {r["event_id"]: r["verdict"] for r in rd(os.path.join(HERE, "..", "..", "c940", "settled_verdicts.csv"))}
own = lambda r: r["x_whose"].startswith("the company's")
notdc = lambda r: r["x_load_kind"].startswith("not data centers")
num = lambda v: int(float(v)) if float(v) == int(float(v)) else float(v)
unsure = lambda r: Q[r["x_slug"]] if verdict.get(r["event_id"]) == "not sure" else None
bad, lines, seen = [], [], set()
for l in rd(os.path.join(IN, "lines_980.csv")):
    r = by.get(l["event_id"])
    if not r: bad.append((l["event_id"], "no such row")); continue
    k = (l["grid"], l["company"], r["status"]); g = GRID.get(r["x_grid"])
    if k in seen: bad.append((k, "two figures for one stage"))
    seen.add(k)
    if r["status"] not in STAGES: bad.append((k, "stage " + r["status"]))
    if not own(r) or notdc(r): bad.append((k, "another body's figure, or not data centers"))
    if l["grid"] in GRID.values() and g not in (l["grid"], None): bad.append((k, "the row's grid is " + r["x_grid"]))
    if l["grid"] == "elsewhere" and g: bad.append((k, "the row names " + g))
    newer = [x for x in fig if x["parties"] == r["parties"] and x["status"] == r["status"] and own(x) and not notdc(x) and x["event_date"] > r["event_date"] and x["x_state"] == r["x_state"]]
    lines.append(dict(id=r["event_id"], grid=l["grid"], company=l["company"], state=r["x_state"] or None, stage=r["status"], mw=num(r["mw"]), filed=r["event_date"], form=r["x_form"], url=r["source_url"],
                      says=l["says"], caution=l["caution"] or None, unsure=unsure(r), one_customer=l["one_customer"] == "yes", newer_rows_same_stage=len(newer)))
if bad: print("REFUSED"); [print("  ", b) for b in bad]; sys.exit(1)
order = lambda x: (x["company"], STAGES.index(x["stage"]))
allrows = [dict(id=r["event_id"], company=r["parties"], parent=r["x_parent"], state=r["x_state"] or None, grid=GRID.get(r["x_grid"]), area=r["x_grid"] or None, stage=r["status"], mw=num(r["mw"]), filed=r["event_date"], form=r["x_form"],
                url=r["source_url"], measure=r["x_measure_words"], unsure=unsure(r), known_limit=verdict.get(r["event_id"]) == "known limits" or None) for r in fig if own(r) and not notdc(r)]
left = dict(another_bodys=sum(not own(r) for r in fig), not_data_centers=sum(own(r) and notdc(r) for r in fig))
none = sorted(r["x_parent"] for r in rows if r["status"] == "none named")
os.makedirs(OUT, exist_ok=True)
head = dict(source="U.S. Securities and Exchange Commission, EDGAR: the utilities' own filings", license="public (SEC website dissemination)", filed_from=min(r["event_date"] for r in fig), filed_to=max(r["event_date"] for r in fig),
            rule="Never add two figures: one load can stand in two filings, two stages or two companies.")
json.dump(dict(**head, grids={g: sorted([l for l in lines if l["grid"] == g], key=order) for g in ("ercot", "caiso", "nyiso", "miso", "pjm", "spp", "isone", "elsewhere", "across")},
               rows=allrows, left_out=left, none_named=none), open(os.path.join(OUT, "utility_filings.json"), "w", encoding="utf-8", newline="\n"), indent=0, ensure_ascii=False)
# DTE's signed 2,400 MW is two customers, each a gigawatt or more by its own row
PARTS = [(l["grid"], l["company"], l["event_id"], l["says"]) for l in rd(os.path.join(IN, "parts_980.csv"))]
parts = [dict(id=e, grid=g, company=c, state=by[e]["x_state"], stage=by[e]["status"], mw=num(by[e]["mw"]), filed=by[e]["event_date"], form=by[e]["x_form"], url=by[e]["source_url"], says=s, caution=None, unsure=unsure(by[e]), one_customer=True) for g, c, e, s in PARTS]
GW = [l for l in lines if l["stage"] == "under agreement" and l["mw"] >= 1000]
json.dump(dict(**head, threshold_mw=1000, one_customer=sorted([l for l in GW if l["one_customer"]] + parts, key=lambda l: -l["mw"]), signed_in_all=sorted([l for l in GW if not l["one_customer"]], key=lambda l: -l["mw"]),
               one_customer_not_signed=sorted([l for l in lines if l["one_customer"] and l["stage"] == "asked" and l["mw"] >= 1000], key=lambda l: -l["mw"]),
               in_service=sorted([l for l in lines if l["stage"] == "in service"], key=lambda l: -l["mw"])), open(os.path.join(OUT, "gigawatt.json"), "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
print(len(lines), "lines,", len({l["company"] for l in lines}), "companies;", len(allrows), "rows,", sum(bool(r["unsure"]) for r in allrows), "marked not sure; left out", left, "; none named", len(none))
print("not the newest filing of its stage:", [(l["company"], l["stage"], l["mw"], l["filed"], l["newer_rows_same_stage"]) for l in lines if l["newer_rows_same_stage"]])
for l in GW: print("  1 GW+", l["company"], l["mw"], "one customer" if l["one_customer"] else "", "NOT SURE" if l["unsure"] else "")
