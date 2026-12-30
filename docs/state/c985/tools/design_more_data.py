"""Energy Research Warehouse (ERW), chain 985 (sessions 33037 to 33042): the figures of the Storage, Storage owners, Queues outside the grids, Large load,
Industry and Energy per AI query directions, all from the site's own page files. No request is made.

    python docs/state/c985/tools/design_more_data.py

  store   site/data/storage/places.json (EIA-860M): battery MW by the year each unit still running began, the country and each state; the MW planned by year
  own     site/data/storage_owners.json (EIA-860M): MW of each owner, largest first, by grid; the owners are EIA's names, project companies not joined to a parent
  outq    site/data/queue_places.json (LBNL, 2026 edition): active MW of the queues outside the seven grids, by owner, kind and entry year; and by state
  load    site/data/datacenter/utility_filings.json: each utility's own figure at each stage; figures are never added
  ind     site/data/industry.json (EIA): industrial energy by fuel and year, whole years; the 21 industries of 2022, all energy and electricity
  ai      site/data/ai_energy.json: published figures of energy, each in the unit printed and in Wh
Writes site/data/design985/more.json.
"""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
D = os.path.join(ROOT, "site", "data")
load = lambda *f: json.load(open(os.path.join(D, *f), encoding="utf-8"))

p = load("storage", "places.json")
YS = [str(y) for y in range(2015, 2027)]
def run(b):
    b, t, out = b["by_year_of_start"], 0.0, []
    for y in YS:
        t = sum(v["mw"] for k, v in b.items() if k <= y); out.append(round(t))
    return out
st = p["states"] if isinstance(p["states"], dict) else {x["state"]: x for x in p["states"]}
store = {"years": YS, "us": run(p["us"]), "planned": [[y, round(v["mw"]), round(v["under_construction_mw"])] for y, v in sorted(p["us"]["planned_by_year"].items())], "mwh": round(p["us"]["operating_mwh"]), "states": {k: run(v) for k, v in st.items() if v["operating_mw"]}, "vintage": p["vintage"], "names": {k: v["name"] for k, v in load("design985", "where.json")["states"].items()}}
assert abs(store["us"][-1] - p["us"]["operating_mw"]) < 1, (store["us"][-1], p["us"]["operating_mw"])
assert abs(sum(v[-1] for v in store["states"].values()) - store["us"][-1]) < 40, sum(v[-1] for v in store["states"].values())
print("storage", store["us"], sorted(((v[-1], k) for k, v in store["states"].items()), reverse=True)[:6], len(store["states"]))

o = load("storage_owners.json"); own = {}
for g in ("us", "caiso", "ercot", "outside_isos", "miso", "isone", "pjm", "spp", "nyiso"):
    r = sorted(((round(v["grids"][g].get("operating_mw") or 0, 1), v["name"]) for v in o["owners"].values() if g in v["grids"] and v["grids"][g].get("operating_mw")), reverse=True)
    tot = o["grids"][g]["operating_mw"]; assert abs(sum(a for a, _ in r) - tot) < 1, (g, sum(a for a, _ in r), tot)
    own[g] = {"mw": round(tot, 1), "n": len(r), "top": [[n, m] for m, n in r[:12]], "run": [round(100 * sum(a for a, _ in r[:k + 1]) / tot, 2) for k in range(len(r) if g == "us" else min(20, len(r)))]}
    print(g, own[g]["n"], own[g]["run"][:5], next(i + 1 for i, v in enumerate(own[g]["run"] if g == "us" else own[g]["run"] + [100]) if v >= 50))

q = load("queue_places.json")
KIND = lambda t: "Solar and battery" if "Solar" in t and "Battery" in t else "Solar" if t.startswith("Solar") else "Wind" if "Wind" in t else "Gas" if t.startswith("Gas") else "Battery" if "Battery" in t else "Other"
outq = {"owners": [], "states": {}}
for x in sorted(q["owners"], key=lambda x: -sum(x["active_mw_by_type"].values()))[:12]:
    k = {}
    for t, mw in x["active_mw_by_type"].items(): k[KIND(t)] = k.get(KIND(t), 0) + mw
    a = x["by_status"]; outq["owners"].append([x["owner"], round(sum(k.values())), {a_: round(b) for a_, b in k.items()}, {s: round(v["mw"]) for s, v in a.items()}, {y: round(v) for y, v in x["active_mw_by_year"].items()}, list(x["states"])[:4]])
outq["total"] = round(sum(sum(x["active_mw_by_type"].values()) for x in q["owners"])); outq["n"] = len(q["owners"])
for s in q["states"]: outq["states"][s["state"]] = [s["name"], round(s["active_mw"]), s["active_entries"], round(s["share_outside_pct"]), bool(s["no_public_queue"]), len(s["owners"])]
print("queues", outq["total"], [(x[0], x[1], x[2]) for x in outq["owners"][:4]], sorted(((v[1], k) for k, v in outq["states"].items()), reverse=True)[:5], [k for k, v in outq["states"].items() if v[4]])

f = load("datacenter", "utility_filings.json")
big = [[l["company"], l["stage"], l["mw"], l["filed"], l["says"], l["caution"] or "", l["grid"], l["url"]] for l in f["lines"]]

i = load("industry.json"); m = i["monthly"]; yrs = [str(y) for y in range(1973, 2026)]
ks = {y: [j for j, t in enumerate(m["months"]) if t[:4] == y] for y in yrs}; assert all(len(v) == 12 for v in ks.values())
ind = {"years": yrs, "fuel": {n: [round(sum(m["by_source"][n][j] for j in ks[y])) for y in yrs] for n in ("natural_gas", "petroleum", "electricity_retail_sales", "renewables", "coal")}, "made": []}
for c in i["industries"]["ranked_3_digit"]:
    x = i["industries"]["industries"][c]; u = x["by_region"]["us"]; ind["made"].append([x["name"], u["total"], u.get("net_electricity")])
print("industry", ind["fuel"]["coal"][0], ind["fuel"]["coal"][-1], sum(x[1] for x in ind["made"]), [x[0] for x in ind["made"] if x[2] is None])

UNIT = {"Wh": 1, "kWh": 1e3, "MWh": 1e6, "TWh": 1e12}
ai = [[r["event_id"][10:], r["parties"], r["x_value"], r["x_unit"], r["x_value"] * UNIT[r["x_unit"]], r["x_measures"], r["x_subject"], r["event_date"], r["x_page"], r["source_url"]] for r in load("ai_energy.json")["rows"]]
z = os.path.join(D, "design985", "more.json")
json.dump({"_about": "Written by docs/state/c985/tools/design_more_data.py", "store": store, "own": own, "outq": outq, "load": big, "ind": ind, "ai": ai}, open(z, "w", encoding="utf-8", newline="\n"), separators=(",", ":"), ensure_ascii=False)
print("bytes", os.path.getsize(z))
