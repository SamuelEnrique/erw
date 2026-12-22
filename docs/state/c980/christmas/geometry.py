#!/usr/bin/env python3
"""Chain 980 part A: the thirteen regions as shapes that fill the lower 48, for a post still.

The areas are HIFLD's Control Areas (public; site/data/regions/ba_boundaries.json), joined by EIA region. They overlap
and leave small gaps, so the land is cut into a grid of points: a point takes the region of the smallest authority area
that covers it, or else of the nearest area. That is a drawing aid and moves no figure. Enclaves under 25,000 km2 are drawn with the region around them. State outlines: us-atlas 10m
(Census Bureau cartographic boundaries). Projection: Albers equal area for the lower 48 (EPSG:5070).
Usage: geometry.py <ba_boundaries.json> <states-10m.json> <out.json>
"""
import json, sys
import numpy as np, shapely
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely.ops import unary_union, transform
from pyproj import Transformer

T = Transformer.from_crs(4326, 5070, always_xy=True).transform
ba = json.load(open(sys.argv[1], encoding="utf-8")); topo = json.load(open(sys.argv[2], encoding="utf-8"))
sc, tr = topo["transform"]["scale"], topo["transform"]["translate"]
arcs = [np.cumsum(np.array(a), axis=0) * sc + tr for a in topo["arcs"]]
def ring(ix):
    out = []
    for i in ix:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        out.extend(a if not out else a[1:])
    return out
OUT = {"02", "15", "60", "66", "69", "72", "78"}
states = {}
for g in topo["objects"]["states"]["geometries"]:
    if g["id"] in OUT: continue
    polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
    states[g["properties"]["name"]] = transform(T, unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for p in polys]))
land = unary_union(list(states.values()))
areas = [(f["properties"]["region"], f["properties"]["code"], transform(T, shape(f["geometry"]).buffer(0))) for f in ba["features"] if f["properties"].get("region")]
areas = [a for a in areas if a[2].intersects(land) and a[0] in {"CAL","CAR","CENT","FLA","MIDA","MIDW","NE","NW","NY","SE","SW","TEN","TEX"}]
areas.sort(key=lambda a: a[2].area)
step = 12000.0
x0, y0, x1, y1 = land.bounds
xs, ys = np.arange(x0 - step, x1 + step, step), np.arange(y0 - step, y1 + step, step)
X, Y = np.meshgrid(xs + step / 2, ys + step / 2); P = shapely.points(X.ravel(), Y.ravel())
cell = np.full(P.shape, "", dtype=object)
for r, c, g in areas:
    todo = cell == ""; shapely.prepare(g); hit = np.zeros(P.shape, bool); hit[todo] = shapely.contains(g, P[todo]); cell[hit] = r
near = shapely.dwithin(land.simplify(3000), P, 2 * step); todo = np.where((cell == "") & near)[0]
D = np.stack([shapely.distance(g.simplify(2000), P[todo]) for _, _, g in areas]); names = np.array([a[0] for a in areas], dtype=object)
cell[todo] = names[D.argmin(axis=0)]
print("land points filled by nearest area:", int((shapely.contains(land.simplify(3000), P[todo])).sum()), "of", int(shapely.contains(land.simplify(3000), P).sum()))
# enclaves under 25,000 km2 are given to the region around them, so the picture shows regions and not utilities
from scipy import ndimage
C = cell.reshape(X.shape)
for r in sorted(set(names)):
    lab, n = ndimage.label(C == r)
    for i in range(1, n + 1):
        k = lab == i
        if k.sum() * step * step / 1e6 < 25000:
            ring_ = ndimage.binary_dilation(k) & ~k & (C != ""); v, c = np.unique(C[ring_].astype(str), return_counts=True)
            if len(v): C[k] = v[c.argmax()]
cell = C.ravel()
h = step / 2; regions = {}
for r in sorted(set(names)):
    k = np.where(cell == r)[0]
    g = shapely.union_all(shapely.box(X.ravel()[k] - h, Y.ravel()[k] - h, X.ravel()[k] + h, Y.ravel()[k] + h))
    g = g.buffer(step * 1.1).buffer(-step * 2.2).buffer(step * 1.1)          # round the stair steps
    regions[r] = g.intersection(land)
left = land.difference(unary_union(list(regions.values())))                      # slivers the rounding leaves
for p in getattr(left, "geoms", [left]):
    best = max(regions, key=lambda r: regions[r].buffer(3000).intersection(p).area); regions[best] = regions[best].union(p.buffer(1))
b = land.bounds; W = 1000.0; k = W / (b[2] - b[0])
def path(g, tol):
    s = []
    g = g.simplify(tol)
    for p in getattr(g, "geoms", [g]):
        if p.geom_type != "Polygon" or p.area < 1.5e8: continue
        for rg in [p.exterior, *p.interiors]:
            if Polygon(rg).area < 1.5e8: continue
            s.append("M" + "L".join(f"{(x - b[0]) * k:.1f},{(b[3] - y) * k:.1f}" for x, y in rg.coords[:-1]) + "Z")
    return "".join(s)
def pt(g):
    q = max(getattr(g, "geoms", [g]), key=lambda p: p.area); c = shapely.maximum_inscribed_circle(q, tolerance=8000).coords[0]
    return [round((c[0] - b[0]) * k, 1), round((b[3] - c[1]) * k, 1)]
json.dump({"width": W, "height": round((b[3] - b[1]) * k, 1), "regions": {r: {"d": path(g, 2500), "at": pt(g), "km2": round(g.area / 1e6)} for r, g in regions.items()},
           "states": path(MultiPolygon([p for g in states.values() for p in getattr(g, "geoms", [g])]), 2500) if False else "".join(path(g, 2500) for g in states.values())},
          open(sys.argv[3], "w"))
print({r: round(g.area / 1e6) for r, g in regions.items()}, "uncovered km2", round(land.difference(unary_union(list(regions.values()))).area / 1e6))
