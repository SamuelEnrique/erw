"""Energy Research Warehouse (ERW), chain 985 (session 33005): the figures of the two design directions for Datacenters.

    python docs/state/c985/tools/design_dc_data.py

Writes site/data/design985/datacenter.json from the page's own hourly files (site/data/datacenter/), for the main place of
ERCOT, CAISO and SPP. A flat load pays the plain mean of the hours held. For each year, the one under way by its whole months:
the mean, the hours held, and the hours not held. For the last twelve whole months: the mean, and what the mean of the
remaining hours is when the dearest 0, 10, 20 ... 1,000 hours are stepped off. Nothing is filled: an hour not held is left out.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "site", "data"))
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
STEP, MOST = 10, 1000


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def main():
    index, home, out = load("datacenter/index.json"), load("design985/home.json"), {}
    for g in ("ercot", "caiso", "spp"):
        G = index["grids"][g]
        place = G["main"]
        region = next(r for r in G["regions"] if r["id"] == place)
        years = []
        for y in G["years"]:
            f = load(f"datacenter/{g}_{y}.json")
            v = f["regions"].get(place, {}).get("rt")
            if not v:
                continue
            v, whole = v["v"], 12
            if len(v) < 8760 and y == G["years"][-1]:            # the year under way: its whole months only, as the page counts it
                whole = max(m for m in range(13) if sum(DAYS[:m]) * 24 <= len(v))
                v = v[:sum(DAYS[:whole]) * 24]
            held = [x for x in v if x is not None]
            years.append({"year": y, "mean": round(sum(held) / len(held), 4), "held": len(held), "months": whole, "of": 8760 + (24 if y % 4 == 0 else 0), "over100": round(sum(x for x in held if x > 100) / sum(held), 4)})
        p = [x for x in home["years"][g]["price"] if x is not None]
        s, total = sorted(p, reverse=True), sum(p)
        off, gone = [], 0.0
        for k in range(0, MOST + 1):
            if k % STEP == 0:
                off.append(round((total - gone) / (len(p) - k), 4))
            gone += s[k]
        curve = [round(s[i], 2) for i in range(0, len(s), 24)]
        out[g] = {"grid": G["name"], "place": place, "name": region.get("name") or place, "from": home["years"][g]["from"], "to": home["years"][g]["to"], "held": len(p),
                  "mean": round(total / len(p), 4), "years": years, "off": off, "dearest": s[:10], "curve": curve, "top": round(s[0], 2), "table": region["rt"]["tables"]}
        print(g, place, region.get("name"), out[g]["from"], out[g]["to"], "mean", out[g]["mean"], "bill 100 MW", round(total * 100 / 1e6, 2), "off 100h", off[10], "off 500h", off[50], "top", s[:3])
        print("   ", [(y["year"], y["mean"], y["held"], y["months"], y["over100"]) for y in years])
    doc = {"_about": "Written by docs/state/c985/tools/design_dc_data.py for the design directions of chain 985.", "step": STEP, "grids": out}
    with open(os.path.join(DATA, "design985", "datacenter.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
