"""Session 11417: the three generation-only entries of wind_solar.json (AVRN, GRID, GWA), which the page can show.

site/lib/predictlines.ts windSolarFor: in a file with any shown_for, a place shows the FIRST entry whose shown_for
names it. For every place named in a shown_for: the entry it shows, and the entries it never reaches. Then the size
of the three, as the mean actual output of the history rows each holds, against region-nw's.
"""
import json

with open("site/data/predict/wind_solar.json", encoding="utf-8") as f:
    ws = json.load(f)
places = ws["places"]
named = sorted({p for e in places for p in (e.get("shown_for") or [])})
reached = set()
for p in named:
    first = next(e["place"] for e in places if p in (e.get("shown_for") or []))
    reached.add(first)
    others = [e["place"] for e in places if p in (e.get("shown_for") or [])][1:]
    if others:
        print(f"{p}: shows {first}; never shown: {others}")
print("entries no place shows:", [e["place"] for e in places if e["place"] not in reached])


def mean_actual(e, fuel):
    s = (e.get("fuels") or {}).get(fuel)
    if not s or not s.get("history"):
        return None, 0
    cols = s["history_columns"]
    i = cols.index("actual") if "actual" in cols else None
    if i is None:
        return None, 0
    xs = [r[i] for r in s["history"] if r[i] is not None]
    return (sum(xs) / len(xs) if xs else None), len(xs)


print("history columns", places[0]["fuels"]["wind"]["history_columns"])
by = {e["place"]: e for e in places}
for k in ("region-nw", "ba-avrn", "ba-grid", "ba-gwa"):
    e = by[k]
    for fuel in ("wind", "solar"):
        m, n = mean_actual(e, fuel)
        st = ((e.get("fuels") or {}).get(fuel) or {}).get("status")
        print(f"{k} {fuel}: status {st}, mean actual {m if m is None else round(m, 1)} MW over {n} history rows")
print("generation_only words:", by["ba-avrn"].get("generation_only"))
