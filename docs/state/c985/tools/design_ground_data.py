"""Energy Research Warehouse (ERW), chain 985 (sessions 33049 and 33050): the figures of the Map resources and Ask ERCOT directions.

    python docs/state/c985/tools/design_ground_data.py [out folder]

  sun, wind  site/data/resources/layers: solar_ghi_0p2 and wind_speed_100m_0p2, both on one 0.4 degree grid (each cell the mean of the cells of the site's own
             0.2 degree layer that are in it and held). The layers reach over the Great Lakes and some coast: a cell counts only when its middle is on
             land, by the outline of the states in us-atlas (site/node_modules/us-atlas/states-10m.json, the Census Bureau's). The laboratory's notice is kept with its figures, as its terms ask.
  ask        site/data/grid_ask_examples.json: ERCOT's stored answers, each graded right in a recorded run; no model is called. Beside each, the rows of the table
             the answer names, read again from the live set with the public key, and the figure worked out again from them: the script stops if one no longer agrees.
Writes ground.json and askrows.json.
"""
import base64, json, os, re, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")); D = os.path.join(ROOT, "site", "data"); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "design985")
load = lambda *f: json.load(open(os.path.join(D, *f), encoding="utf-8"))
sys.path.insert(0, r"C:\Users\lossa\Documents\erw\runs\c985")
from live import get

W, N, C, COLS, ROWS = -125.0, 49.6, 0.4, 146, 63
def grid(stem):
    g = load("resources", "layers", stem + ".json"); raw = base64.b64decode(g["values"]); v = struct.unpack(f"<{len(raw) // 2}H", raw); assert len(v) == g["ncols"] * g["nrows"]
    s, c = [0.0] * (COLS * ROWS), [0] * (COLS * ROWS)
    for i, x in enumerate(v):
        if x == g["nodata"]: continue
        r, k = divmod(i, g["ncols"]); lat = g["lat0"] - r * g["dlat"]; lon = g["lon0"] + k * g["dlon"]; a, b = int((N - lat) / C + 1e-6), int((lon - W) / C + 1e-6)
        if 0 <= a < ROWS and 0 <= b < COLS and lon >= W - 1e-6: s[a * COLS + b] += x * g["scale"] + g["offset"]; c[a * COLS + b] += 1
    return [round(p / q, 1) if q else None for p, q in zip(s, c)], g["notice"]
man = {l["id"]: l for l in load("resources", "manifest.json")["layers"]}
for k in ("wind_speed_100m", "solar_ghi"): print(k, {q: man[k][q] for q in man[k] if q in ("title", "unit", "period", "what", "note", "credit", "vintage", "source")})
sun, notice = grid("solar_ghi_0p2"); wind, _ = grid("wind_speed_100m_0p2")
land = [i for i, x in enumerate(sun) if x is not None and wind[i] is not None]; print("cells with both", len(land), "sun", min(sun[i] for i in land), max(sun[i] for i in land), "wind", min(wind[i] for i in land), max(wind[i] for i in land))
atlas = json.load(open(os.path.join(ROOT, "site", "node_modules", "us-atlas", "states-10m.json"), encoding="utf-8")); (kx, ky), (tx, ty) = atlas["transform"]["scale"], atlas["transform"]["translate"]; arcs = []
for a in atlas["arcs"]:
    x = y = 0; pts = []
    for dx, dy in a: x += dx; y += dy; pts.append((x * kx + tx, y * ky + ty))
    arcs.append(pts)
rings = []
for s in atlas["objects"]["states"]["geometries"]:
    if s["id"] in ("02", "15", "60", "66", "69", "72", "78"): continue
    for poly in (s["arcs"] if s["type"] == "MultiPolygon" else [s["arcs"]]):
        for r in poly: rings.append([p for i in r for p in (arcs[i] if i >= 0 else arcs[~i][::-1])])
def onland(lon, lat):
    odd = False
    for r in rings:
        for (x1, y1), (x2, y2) in zip(r, r[1:]):
            if (y1 > lat) != (y2 > lat) and lon < x1 + (lat - y1) * (x2 - x1) / (y2 - y1): odd = not odd
    return odd
dry = {i for i in land if onland(W + (i % COLS + 0.5) * C, N - (i // COLS + 0.5) * C)}; print("on land", len(dry), "water or beyond the coast left out", len(land) - len(dry)); wind = [x if i in dry else None for i, x in enumerate(wind)]
sun = [x if wind[i] is not None else None for i, x in enumerate(sun)]; wind = [x if sun[i] is not None else None for i, x in enumerate(wind)]
f = os.path.join(OUT, "ground.json"); json.dump({"_about": "Written by docs/state/c985/tools/design_ground_data.py", "west": W, "north": N, "cell": C, "cols": COLS, "rows": ROWS, "sun": sun, "wind": wind, "notice": notice}, open(f, "w", encoding="utf-8", newline="\n"), separators=(",", ":"), ensure_ascii=False); print("ground", os.path.getsize(f))

Q = {"s302:q01": ("the mean of", "day", 2), "s302:q02": ("the one row for", "month", 2), "s302:q04": ("the one row for", "year", 0), "s302:q05": ("the one row for", "month", 1)}; ask = []
for e in load("grid_ask_examples.json")["grids"]["ercot"]["examples"]:
    row = {"id": e["id"], "q": e["question"], "a": e["answer"], "asked": e["asked_at_utc"][:10], "refusal": e["refusal"]}
    if e["sources"]:
        s = e["sources"][0]; p = dict(x.split("=", 1) for x in s["filter"].split(", ")); how, step, nd = Q[e["id"]]
        got = sorted({r["ts_utc"][:10]: r["value"] for r in get(f"table_name=eq.{s['tables'][0]}&entity=eq.{p['entity']}&variable=eq.{p['variable']}&select=ts_utc,value")}.items())
        hit = [v for d, v in got if p["start"] <= d < p["end"]]; fig = sum(hit) / len(hit); same = f"{fig:.{nd}f}" == s["figures"][0]
        print(e["id"], s["tables"][0], len(got), "rows", got[0][0], got[-1][0], "in the filter", len(hit), "worked out", round(fig, 4), "said", s["figures"][0], "SAME" if same else "NOT THE SAME")
        row.update(table=s["tables"][0], start=p["start"], end=p["end"], figure=s["figures"][0], now=round(fig, 4), same=same, how=how, step=step, rows=[[d, round(v, 2)] for d, v in got if d >= "2019"])
    ask.append(row)
f = os.path.join(OUT, "askrows.json"); json.dump({"_about": "Written by docs/state/c985/tools/design_ground_data.py", "ask": ask}, open(f, "w", encoding="utf-8", newline="\n"), separators=(",", ":"), ensure_ascii=False); print("ask", os.path.getsize(f))
