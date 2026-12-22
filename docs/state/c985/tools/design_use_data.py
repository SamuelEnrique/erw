"""Energy Research Warehouse (ERW), chain 985 (sessions 33020 and 33021): the figures of the Demand growth and the Supply directions.

    python docs/state/c985/tools/design_use_data.py <warehouse/output folder>

  demand  the page's own file (site/data/demand_growth.json, EIA-930): each full year's average, peak and average by clock hour
  tanks   EIA's weekly stocks (eia_gas_storage_weekly, eia_petroleum_stocks_weekly): every week since 2010, and for each of the last 53 weeks the
          mean, low and high of the five years before it, each read 52 weeks at a time (the page's own rule, warehouse/derived/supply_page.py back and at)
Writes site/data/design985/use.json and prints its own figure beside the page's for the page's newest week.
"""
import csv, datetime as dt, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
OUT = sys.argv[1]
AREA = [("ERCO", "Texas"), ("CISO", "California"), ("PJM", "The Mid-Atlantic"), ("MISO", "The Midwest"), ("SWPP", "The Plains"), ("NYIS", "New York"), ("ISNE", "New England"), ("US48", "The Lower 48")]
TANK = [("eia_gas_storage_weekly", "eia:NW2_EPG0_SWO_R48_BCF", "Natural gas", 1), ("eia_petroleum_stocks_weekly", "eia:WCESTUS1", "Crude oil", 1000), ("eia_petroleum_stocks_weekly", "eia:WGTSTUS1", "Gasoline", 1000),
        ("eia_petroleum_stocks_weekly", "eia:WDISTUS1", "Diesel and heating oil", 1000), ("eia_petroleum_stocks_weekly", "eia:WKJSTUS1", "Jet fuel", 1000), ("eia_petroleum_stocks_weekly", "eia:WCSSTUS1", "The strategic oil reserve", 1000)]
load = lambda f: json.load(open(os.path.join(ROOT, "site", "data", f), encoding="utf-8"))
g, areas = load("demand_growth.json"), []
for code, name in AREA:
    a = g["areas"][code]
    ys = {}
    for y in range(2019, 2026):
        v = a["years"][str(y)]
        assert v["hours_used"] >= g["near_year"] * v["hours_in_year"], (code, y, v["hours_used"])
        ys[y] = [round(v["avg_demand_mw"]), round(v["peak_demand_mw"]) if "peak_demand_mw" in v else None, [round(v[f"avg_demand_mw_h{h:02d}"]) for h in range(24)]]
    areas.append([code, name, a["name"], ys])
    print(code, "average", round(100 * (ys[2025][0] / ys[2019][0] - 1), 2), "peak", ys[2019][1], ys[2025][1], "MW", ys[2019][0], ys[2025][0])
series = {}
for t in {x[0] for x in TANK}:
    with open(os.path.join(OUT, t + ".csv"), encoding="utf-8", newline="") as h:
        for r in csv.DictReader(l for l in h if not l.startswith("#")):
            series.setdefault(r["entity"], {})[dt.date.fromisoformat(r["ts_utc"][:10])] = float(r["value"])
tanks = []
for t, e, name, div in TANK:
    s = {d: v / div for d, v in series[e].items()}
    ds = sorted(s)
    def back(d, k):
        want = d - dt.timedelta(days=364 * k)
        near = [x for x in (want + dt.timedelta(days=j) for j in (0, -1, 1, -2, 2, -3, 3)) if x in s]
        return s[near[0]] if near else None
    weeks = []
    for d in ds[-53:]:
        five = [back(d, k) for k in range(1, 6)]
        assert None not in five, (name, d)
        weeks.append([d.isoformat(), round(s[d], 3), round(sum(five) / 5, 2), min(five), max(five)])
    top = max(ds, key=lambda x: s[x])
    tanks.append({"id": e, "name": name, "unit": "Bcf" if div == 1 else "million barrels", "weeks": weeks, "record": [top.isoformat(), s[top]], "from": ds[0].isoformat()})
    print(name, weeks[-1], "record", top, s[top])
gas = {d: v for d, v in series[TANK[0][1]].items()}
page = next(r for r in load("supply.json")["rows"] if r["id"] == "eia-nw2-epg0-swo-r48-bcf")
mine = next(w for w in tanks[0]["weeks"] if w[0] == page["last"]["t"])
print("check", mine, "page", page["last"], page["avg5"])
assert abs(mine[2] - page["avg5"]["v"]) < 0.11
years = {}
for d, v in sorted(gas.items()):
    years.setdefault(d.year, []).append([d.timetuple().tm_yday, v])
out = {"_about": "Written by docs/state/c985/tools/design_use_data.py", "demand": {"built": g["built"][:10], "areas": areas}, "tanks": tanks, "gas": years}
p = os.path.join(ROOT, "site", "data", "design985", "use.json")
json.dump(out, open(p, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
print("bytes", os.path.getsize(p))
