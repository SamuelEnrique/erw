"""Energy Research Warehouse (ERW), chain 985 (sessions 33043 to 33048): the figures of the One hub, Research card, Bill, One company, Policy for one state and
Data faults directions, all from the site's own page files, and one public read of the live set for the bill's wholesale price.

    python docs/state/c985/tools/design_learn_data.py

  hub      site/data/datacenter/ercot_2026.json: the Hub Average's day-ahead and real-time price, the last 30 days both hold, hour by hour (Central standard time)
  gas      site/data/findings/gas_sets_price.json: the share of hours priced below a gas plant's fuel, at three heat rates
  whole    cost_of_power_monthly in the live set (public key): the load-weighted real-time price of September 2026, the newest month whole at all three places
  fleet    site/data/companies: the ten largest owners of plants, by EIA's owner: MW by the year each unit still running began, and by fuel
  pol      site/data/policy/monitor.json: federal and state records that name a state, by state, month and body, with the newest twelve titles of each
  faults   site/data/data_faults.json: the public log of faults found in publishers' data
Writes site/data/design985/learn.json.
"""
import datetime as dt, glob, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
D = os.path.join(ROOT, "site", "data")
load = lambda *f: json.load(open(os.path.join(D, *f), encoding="utf-8"))

h = load("datacenter", "ercot_2026.json")["regions"]["HB_HUBAVG"]; assert h["da"]["s"] == h["rt"]["s"] == 0
end = min(len(h["da"]["v"]), len(h["rt"]["v"])) // 24 * 24; a = end - 720
hub = {"first": str(dt.date(2026, 1, 1) + dt.timedelta(days=a // 24)), "last": str(dt.date(2026, 1, 1) + dt.timedelta(days=end // 24 - 1)), "da": h["da"]["v"][a:end], "rt": h["rt"]["v"][a:end]}
ok = [(x, y) for x, y in zip(hub["da"], hub["rt"]) if x is not None and y is not None]
print("hub", hub["first"], hub["last"], len(ok), "means", round(sum(x for x, _ in ok) / len(ok), 2), round(sum(y for _, y in ok) / len(ok), 2), "rt range", min(y for _, y in ok), max(y for _, y in ok))

g = load("findings", "gas_sets_price.json"); gas = {"years": g["chart"]["x"], "computed": g["computed_at"][:10], "of": {s["name"]: {k: [None if v is None else round(v, 1) for v in w] for k, w in s["sensitivity"].items()} for s in g["chart"]["series"]}}

sys.path.insert(0, r"C:\Users\lossa\Documents\erw\runs\c985")
from live import get
whole = {}
for e in ("caiso:TH_NP15_GEN-APND", "caiso:TH_SP15_GEN-APND", "ercot:HB_HUBAVG"):
    r = {x["variable"]: x["value"] for x in get(f"table_name=eq.cost_of_power_monthly&entity=eq.{e}&variable=in.(rt_load_weighted,rt_load_hours,hours_in_month)&ts_utc=gte.2026-09-01&ts_utc=lt.2026-09-28&select=variable,value")}
    assert r["rt_load_hours"] == r["hours_in_month"] == 720, r
    whole[e] = r["rt_load_weighted"]
print("wholesale", whole)

ix = load("companies", "index.json"); want = [r[0] for r in sorted(ix["rows"], key=lambda r: -(r[8] or 0))[:10]]; fleet = {}
for f in glob.glob(os.path.join(D, "companies", "c", "*.json")):
    for k, c in json.load(open(f, encoding="utf-8")).items():
        if k in want:
            y = {q[0]: round(q[1], 1) for q in c["years"] if q[1]}; assert abs(sum(y.values()) - c["figures"]["plants_mw"]) < 2, (k, sum(y.values()), c["figures"]["plants_mw"])
            fleet[k] = {"name": c["name"], "parent": c.get("parent") or "", "mw": c["figures"]["plants_mw"], "plants": c["figures"]["n_plants"], "planned": c["figures"]["planned_mw"], "states": c["states"], "fuel": c["fuel"], "years": y}
fleet = {k: fleet[k] for k in want}; print("fleet", [(v["name"], v["mw"], len(v["years"])) for v in fleet.values()])

m = load("policy", "monitor.json"); pol = {}
paused = [str(p) for p in load("policy", "paused.json")] if os.path.exists(os.path.join(D, "policy", "paused.json")) else []
for r in m["rows"]:
    for s in r.get("states") or []:
        p = pol.setdefault(s, {"n": 0, "month": {}, "body": {}, "new": []}); p["n"] += 1
        p["month"][r["date"][:7]] = p["month"].get(r["date"][:7], 0) + 1; p["body"][r["body"]] = p["body"].get(r["body"], 0) + 1
        p["new"].append([r["date"], r["body"], r["instrument"].replace("_", " "), r["title"][:170], (r.get("sources") or [""])[0]])
for p in pol.values(): p["new"] = sorted(p["new"], reverse=True)[:6]
print("policy", len(pol), m["built"], paused[:3], pol["MD"]["n"], pol["MD"]["month"], pol["MD"]["new"][:2])

f = load("data_faults.json"); faults = [[r["id"], r["title"], r["publisher"].split(" (")[0].split(",")[0], r["first"], r["last"], r["status"], r["resolution"], r["erw_does"].split(". ")[0][:220], len(r["tables"])] for r in f["rows"]]
print("faults", len(faults), f["built"])
z = os.path.join(D, "design985", "learn.json")
json.dump({"_about": "Written by docs/state/c985/tools/design_learn_data.py", "hub": hub, "gas": gas, "whole": whole, "fleet": fleet, "pol": pol, "pol_built": m["built"], "faults": faults, "faults_built": f["built"][:10]}, open(z, "w", encoding="utf-8", newline="\n"), separators=(",", ":"), ensure_ascii=False)
print("bytes", os.path.getsize(z))
