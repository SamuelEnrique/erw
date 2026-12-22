"""Energy Research Warehouse (ERW), chain 985 (sessions 33025 to 33030): the figures of the Every state, Consumption, Spare power, Congestion, How clean and
Exchange directions, all from the site's own page files. No request is made.

    python docs/state/c985/tools/design_where_data.py

  states   site/data/states/*.json: each state's generation a year by fuel since 2001 (EIA, Electric Power Monthly), as shares of the state's total
  sales    the same files' retail sales by month (EIA-861M): the twelve months to each December, and to the newest month, by who uses it
  spare    site/data/curtailment/where_when.json: hours below zero by month and hour, by place, newest 12 months; CAISO's cut energy by month and hour
  jam      site/data/conditions/congestion.json: what congestion adds to or takes from the price at nine places a year, and SPP's costliest lines of 2026
  clean    site/data/regions/mix/*.json (public, EIA-930): the carbon-free share of generation by clock hour, newest twelve months, 13 regions, and of
           November 2019 against November 2026. Not site/data/clean/: its table, clean_energy_summary, needs a license.
  trade    site/data/regions/trade_matrix.json: energy between the 13 regions, Canada and Mexico, a year
Writes site/data/design985/where.json.
"""
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
D = os.path.join(ROOT, "site", "data")
load = lambda *f: json.load(open(os.path.join(D, *f), encoding="utf-8"))
FUEL = ["coal", "natural_gas", "nuclear", "hydro", "wind", "solar", "other"]

states, sales = {}, {}
for f in sorted(os.listdir(os.path.join(D, "states"))):
    if f == "index.json":
        continue
    j = load("states", f)
    g, r, k = j["generation"], j["retail"], j["state"].lower()
    a, ys = g["annual"], g["years"]
    rows = {}
    for i, y in enumerate(ys):
        tot = a["total"][i]
        if not tot:
            continue
        v = {n: (a[n][i] or 0) for n in a if n != "total"}
        rows[y] = [round(100 * v[n] / tot, 1) for n in FUEL[:-1]] + [round(100 * sum(v[n] for n in v if n not in FUEL) / tot, 1), round(tot / 1e6, 1)]
    states[k] = {"name": j["name"], "years": rows}
    m, s, p = r["months"], r["sales_mwh"], r["price_usd_per_mwh"]
    roll = {}
    for i in range(11, len(m)):
        if m[i][5:] == "12" or i == len(m) - 1:
            w = [[s[n][q] for q in range(i - 11, i + 1)] for n in ("residential", "commercial", "industrial", "all")]
            roll[m[i]] = [round(sum(x) / 1e6, 3) if None not in x else None for x in w]
    sales[k] = roll
last = max(sales["us"])
print("states", len(states), "years", list(states["tx"]["years"])[0], list(states["tx"]["years"])[-1], "tx 2025", states["tx"]["years"]["2025"], "us", states["us"]["years"]["2025"])
print("sales us", last, sales["us"][last], sales["us"]["2019-12"])
none = [k for k in sales if any(v is None for q in sales[k].values() for v in q)]
print("states with a gap in a sector:", none)

w = load("curtailment", "where_when.json")
NAME = {"ercot:HB_WEST": "West Texas", "ercot:HB_NORTH": "North Texas", "ercot:HB_HOUSTON": "Houston", "ercot:HB_SOUTH": "South Texas", "caiso:TH_NP15_GEN-APND": "Northern California", "caiso:TH_ZP26_GEN-APND": "Central California", "caiso:TH_SP15_GEN-APND": "Southern California", "spp:SPPNORTH_HUB": "The northern Plains", "spp:SPPSOUTH_HUB": "The southern Plains"}
spare = []
for p in w["prices"]:
    if p["id"] not in NAME:
        continue
    y25, y26 = p["matrix"]["2025"], p["matrix"]["2026"]
    neg = [[(y26 if m < 11 else y25)["negative"][m][h] for h in range(24)] for m in range(12)]
    held = [[(y26 if m < 11 else y25)["held"][m][h] for h in range(24)] for m in range(12)]
    spare.append([p["id"], NAME[p["id"]], p["grid"].upper(), neg, held])
    n, t = sum(map(sum, neg)), sum(map(sum, held))
    print(NAME[p["id"]], n, "of", t, round(100 * n / t, 1), "basis", y26["basis"], y25["basis"])
cut = next(c for c in w["curtailment"] if c["id"] == "caiso")
print("caiso cut keys", [k for k in cut], cut["years"])

g = load("conditions", "congestion.json")
PN = {"spp:SPPNORTH_HUB": "The northern Plains", "spp:SPPSOUTH_HUB": "The southern Plains", "caiso:TH_NP15_GEN-APND": "Northern California", "caiso:TH_ZP26_GEN-APND": "Central California", "caiso:TH_SP15_GEN-APND": "Southern California", "caiso:DLAP_SDGE-APND": "San Diego's customers", "caiso:DLAP_PGAE-APND": "PG&E's customers", "caiso:DLAP_SCE-APND": "Southern California Edison's customers"}
jam = [[p["id"], PN[p["id"]], p["grid"].upper() if "grid" in p else p["id"].split(":")[0].upper(), [[m[0], m[2], m[4]] for m in p["monthly"]], {y: [v["lmp_mean"], v["congestion_mean"], v["hours"]] for y, v in p["by_year"].items()}] for s in ("spp", "caiso") for p in g["places"][s] if p["id"] in PN]
print("jam", [(j[1], j[3][0][0], j[3][-1][0], j[4]["2026"]) for j in jam])
c = g["constraints"]["spp"]
lines = []
for i in c["top"]["2026"]["by_cost"][:12]:
    x = c["constraints"][i]
    y = x["by_year"]["2026"]
    lines.append([x["name"], x["monitored"], x["type"], y["hours"], y["cost"], round(y["abs_mean"], 2)])
    print("  line", lines[-1])

CF, REST = ("nuclear", "wind", "solar", "hydro"), ("natural_gas", "coal", "other")
MONTH = "2026-11"  # the newest month; Florida's is incomplete, so it is null
clean = {}
for k in sorted(os.listdir(os.path.join(D, "regions", "mix"))):
    j = load("regions", "mix", k)
    assert j["license"] == "public"
    ms, day, batt = sorted(j["months"])[-12:], {}, []
    for m in ms:
        v = j["months"][m]["avg"]
        put = lambda ns, h: sum(max(0, v[n][h] or 0) for n in ns if v.get(n))
        # where EIA's "other" goes below zero it holds batteries charging: they store power and make none, so that month's "other" is left out
        bat = min(q for q in v["other"] if q is not None) < 0 if v.get("other") and any(q is not None for q in v["other"]) else False
        rest = REST[:2] if bat else REST
        if bat: batt.append(m)
        day[m] = [round(100 * put(CF, h) / (put(CF, h) + put(rest, h)), 1) for h in range(24)]
    # a month's share, energy over energy: the newest November and November 2019; null where the month is not held whole
    def share(q):
        rows = [j["months"].get(m) for m in q]
        if None in rows:
            return None
        big = [max(CF + REST[:2], key=lambda n: r.get(n + "_mwh") or 0) for r in rows]
        total = sum(100 * r[n + "_mwh"] / r[n + "_share_pct"] for r, n in zip(rows, big))
        return round(100 * sum(max(0, r.get(n + "_mwh") or 0) for r in rows for n in CF) / total, 1)
    clean[k[:-5].upper()] = {"name": j["name"], "months": day, "then": share([MONTH.replace("2026", "2019")]), "now": share([MONTH])}
    print(k, j["name"], j["tz"], ms[0], ms[-1], clean[k[:-5].upper()]["then"], clean[k[:-5].upper()]["now"], day[ms[-1]][::6], "batteries in other:", len(batt), "storage printed:", any(q for q in (j["months"][ms[-1]]["avg"].get("storage") or [])))
t = load("regions", "trade_matrix.json")
trade = [[r["a"], r["b"], r["year"], round(r["mean_mwh"] / 1e6, 3)] for r in t["region_pairs"] if r["mean_mwh"] is not None and r["year"] >= 2019]
print("trade", len(trade), t["years"], t["upto"])
p = os.path.join(D, "design985", "where.json")
json.dump({"_about": "Written by docs/state/c985/tools/design_where_data.py", "states": states, "sales": sales, "sales_to": last, "spare": spare, "spare_built": w["built"][:10], "jam": jam, "lines": lines, "clean": clean, "trade": trade, "trade_to": t["upto"]}, open(p, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
print("bytes", os.path.getsize(p))
