"""Chain 1001 (session 43000): the shapes of EIA's thirteen regions for the front page's map.

    <repo python> docs/state/c1001/tools/region_shapes.py

Reads site/data/regions/ba_boundaries.json (the balancing authority areas, HIFLD control areas, as of 2021; docs/methods/ba_boundaries.md)
and site/data/eia930_ba_names.json (the region EIA gives each authority), joins the areas of one region, clips them to the Lower 48 as the map
draws it, and writes site/data/design1001/regions.json: one path a region in the map's own units (975 by 610). Nothing is drawn by hand: a place in
no authority's area stays empty, and where two areas overlap the smaller one keeps the ground.
"""
import json
import math
import pathlib
import re

from shapely.geometry import LineString, Polygon, shape
from shapely.ops import polygonize, transform, unary_union

ROOT = pathlib.Path(__file__).resolve().parents[4]
SITE = ROOT / "site" / "data"
read = lambda p: json.loads((SITE / p).read_text(encoding="utf-8"))

# d3-geo's geoAlbers, as design_home_data.mjs sets it: parallels 29.5 and 45.5, rotated 96 degrees, centered at -0.6, 38.7
R = math.radians
S0, S1 = math.sin(R(29.5)), math.sin(R(45.5))
N = (S0 + S1) / 2
C = 1 + S0 * (2 * N - S0)
R0 = math.sqrt(C) / N


def raw(lon, lat):
    r = math.sqrt(C - 2 * N * math.sin(R(lat))) / N
    return r * math.sin(N * R(lon)), R0 - r * math.cos(N * R(lon))


CX, CY = raw(-0.6, 38.7)


def project(lon, lat):
    x, y = raw(lon + 96, lat)
    return 487.5 + 1300 * (x - CX), 305 - 1300 * (y - CY)


def many(xs, ys, *_):
    pts = [project(x, y) for x, y in zip(xs, ys)]
    return [p[0] for p in pts], [p[1] for p in pts]


home = read("design985/home.json")
# the projection is checked against places design_home_data.mjs put on the map with d3-geo
for rid, lon, lat in (("CAL", -119.9, 36.9), ("TEX", -98.9, 31.3), ("NE", -71.6, 43.9), ("FLA", -81.6, 28.1)):
    r = next(q for q in home["regions"] if q["id"] == rid)
    x, y = project(lon, lat)
    if abs(x - r["x"]) > 1 or abs(y - r["y"]) > 1:
        raise SystemExit(f"{rid}: the projection gives {x:.1f},{y:.1f}, the map has {r['x']},{r['y']}")

# the land as the map draws it
rings = []
for sub in re.findall(r"M[^M]+", home["map"]["outline"]):
    pts = [tuple(map(float, q.split(","))) for q in sub.strip("MZ").split("L")]
    if len(pts) >= 3:
        rings.append(LineString(pts + ([pts[0]] if pts[0] != pts[-1] else [])))
land = unary_union(list(polygonize(unary_union(rings)))).buffer(0.6)

doc = read("regions/ba_boundaries.json")
names = read("eia930_ba_names.json")["authorities"]
feats = doc.get("features") or doc.get("authorities") or doc.get("areas")
areas, left = [], []
for f in feats:
    code = (f.get("properties") or f).get("code") or (f.get("properties") or f).get("id") or f.get("id")
    code = str(code).replace("eia930:", "")
    who = names.get(code)
    geom = f.get("geometry") or f
    if not who or who.get("region_code") not in {r["id"] for r in home["regions"]}:
        left.append(code)
        continue
    g = transform(many, shape(geom)).buffer(0)
    areas.append((g.area, who["region_code"], code, g))
areas.sort(key=lambda a: a[0])
taken, got = Polygon(), {}
for _, region, code, g in areas:   # small areas first, so an authority inside another keeps its ground
    got.setdefault(region, []).append(g.difference(taken))
    taken = taken.union(g)
out, sizes = {}, {}
for r in home["regions"]:
    # slivers between neighboring areas of one region are closed (1.6 units, about 8 km), then specks under 30 square units go
    g = unary_union(got[r["id"]]).buffer(1.6).buffer(-1.6).intersection(land).simplify(0.9)
    others = [q for k, v in got.items() if k != r["id"] for q in v]
    g = g.difference(unary_union(others).buffer(-0.8)).buffer(0)
    parts = [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.geom_type == "Polygon" and p.area > 30]
    d = ""
    for p in parts:
        for ring in [p.exterior, *[i for i in p.interiors if Polygon(i).area > 30]]:
            q = [f"{round(x)},{round(y)}" for x, y in ring.coords[:-1]]
            q = [v for i, v in enumerate(q) if i == 0 or v != q[i - 1]]
            if len(q) > 2:
                d += "M" + "L".join(q) + "Z"
    out[r["id"]] = d
    sizes[r["id"]] = sum(p.area for p in parts)
f = SITE / "design1001" / "regions.json"
f.write_text(json.dumps({"_about": "Written by docs/state/c1001/tools/region_shapes.py from site/data/regions/ba_boundaries.json (HIFLD control areas, as of 2021) and EIA's region of each balancing authority. Paths in the front page map's units, 975 by 610.", "regions": out}) + "\n", encoding="utf-8")
print(f"{f.name}: {f.stat().st_size} bytes; {len(areas)} areas in {len(out)} regions; left out: {', '.join(left)}")
print("share of the land covered:", round(sum(sizes.values()) / land.area, 3), {k: round(v) for k, v in sizes.items()})
