"""Session 11417 (chain 770, part E): /forecast after gate 3 (chain 730's v9 files).

1. wind_solar.json before (8965d8b93) and after (origin/main): the places, generation_only, shown_for, and for every
   place of the page's index which wind and solar entry the page shows (site/lib/predictlines.ts windSolarFor:
   a file with any shown_for -> the entry whose shown_for names the place; else the entry of the place's own id or
   the one its net demand names).
2. price_hubs.json and rt_price.json: the hubs and grids before and after; any held grid (NYISO, ISO-NE, MISO).
3. long_ahead.json: section 30 of docs/methods/predict.md re-done from the file.
Standard library only. Run from the worktree root.
"""
import json
import statistics
import subprocess

OLD = "8965d8b93"
HELD = ("nyiso", "isone", "iso-ne", "iso_ne", "miso", "nyis", "isne")


def at(rev, path):
    out = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, check=True).stdout
    return json.loads(out.decode("utf-8"))


def now(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def ws_for(ws, place, named):
    places = ws.get("places", [])
    lists = any(isinstance(p.get("shown_for"), list) for p in places)
    for p in places:
        if lists:
            if place in (p.get("shown_for") or []):
                return p["place"]
        elif p["place"] == (named or place):
            return p["place"]
    return None


print("== 1. wind_solar.json")
wo, wn = at(OLD, "site/data/predict/wind_solar.json"), now("site/data/predict/wind_solar.json")
po = {p["place"]: p for p in wo["places"]}
pn = {p["place"]: p for p in wn["places"]}
print("built", wo.get("built"), "->", wn.get("built"), "| places", len(po), "->", len(pn))
print("added", sorted(set(pn) - set(po)), "removed", sorted(set(po) - set(pn)))
gen = [k for k, p in pn.items() if p.get("generation_only")]
print("generation_only", gen)
for k in gen:
    print("  ", k, "shown_for", pn[k].get("shown_for"), "fuels", sorted((pn[k].get("fuels") or {}).keys()), "name", pn[k].get("name"))
held_ws = [k for k in pn if any(h in k.lower() for h in HELD)]
print("held-grid-named entries", held_ws)
idx = now("site/data/predict/index.json")
ids = [p.get("place") or p.get("id") for p in idx.get("places", [])]
changed = 0
for pid in ids:
    try:
        f = now(f"site/data/predict/{pid}.json")
    except FileNotFoundError:
        continue
    named = ((f.get("series") or {}).get("demand") or {}).get("net_demand", {}) or {}
    named = named.get("wind_solar_place") if isinstance(named, dict) else None
    try:
        fo = at(OLD, f"site/data/predict/{pid}.json")
        namedo = (((fo.get("series") or {}).get("demand") or {}).get("net_demand") or {}).get("wind_solar_place")
    except subprocess.CalledProcessError:
        namedo = None
    a, b = ws_for(wo, pid, namedo), ws_for(wn, pid, named)
    if a != b:
        changed += 1
        print(f"  {pid}: shown {a} -> {b}")
print("places whose wind and solar entry changed:", changed, "of", len(ids))

print("== 2. price_hubs.json, rt_price.json")
for name in ("price_hubs.json", "rt_price.json"):
    o, n = at(OLD, f"site/data/predict/{name}"), now(f"site/data/predict/{name}")
    ho = [(h.get("hub"), h.get("grid"), h.get("status")) for h in o["hubs"]]
    hn = [(h.get("hub"), h.get("grid"), h.get("status")) for h in n["hubs"]]
    print(name, "built", o.get("built"), "->", n.get("built"), "hubs", len(ho), "->", len(hn), "same list:", [h[0] for h in ho] == [h[0] for h in hn])
    print("  grids", sorted({h[1] for h in hn}), "statuses", sorted({str(h[2]) for h in hn}))
    for h in n["hubs"]:
        if any(x in str(h.get("hub", "")).lower() or x in str(h.get("grid", "")).lower() for x in HELD):
            print("  HELD-GRID HUB", h.get("hub"), h.get("status"), "tomorrow", bool(h.get("tomorrow")), "history", bool(h.get("history")))
    keys_o = {k for h in o["hubs"] for k in h}
    keys_n = {k for h in n["hubs"] for k in h}
    print("  keys added", sorted(keys_n - keys_o), "removed", sorted(keys_o - keys_n))
    sf = [(h.get("hub"), h.get("shown_for")) for h in n["hubs"]]
    print("  shown_for sample", sf[:4])
    # does any hub's shown_for name a place whose grid differs from the hub's grid prefix
    rows = n.get("rows") or []
    print("  rows", len(rows), "rows place values", sorted({r[0] for r in rows if r})[:12] if rows and isinstance(rows[0], list) else "n/a")

print("== 3. long_ahead.json, section 30")
la = now("site/data/predict/long_ahead.json")
pl = la["places"]
ph = [(p["place"], h) for p in pl for h in p["horizons"]]
print("places", len(pl), "place-horizons", len(ph))
every = 0
miss = []
mism = 0
choice_bad = 0
for place, h in ph:
    by = h["by_year"]
    beats = [y["mae"]["erw"] is not None and y["mae"]["week_ago"] is not None and y["mae"]["erw"] < y["mae"]["week_ago"] for y in by]
    if any(b != y.get("beats_week_ago") for b, y in zip(beats, by)):
        mism += 1
    if sum(beats) != h["years_beating_week_ago"] or len(by) != h["years"]:
        mism += 1
    if all(beats):
        every += 1
    else:
        miss.append((place, h["horizon_days"], sum(beats), len(by)))
    m2 = h["method_mae_last_2_years"]
    pick = "regression" if m2["regression"] < m2["regression_recent"] else "regression_recent"
    if pick != h["method"]:
        choice_bad += 1
    for y in by:
        if y["mae"]["erw"] != y["mae"][h["method"]]:
            choice_bad += 1
print("beat week-ago every year:", every, "| miss:", len(miss), "| flag mismatches:", mism, "| method not the lower 2-year MAE or erw not the method:", choice_bad)
for m in miss:
    print("  ", m)
for hd in (3, 5, 7):
    xs = [h["all"]["mape"]["erw"] for _, h in ph if h["horizon_days"] == hd]
    ws = [h["all"]["mape"]["week_ago"] for _, h in ph if h["horizon_days"] == hd]
    print(f"h={hd}: median MAPE erw {statistics.median(xs):.2f} week_ago {statistics.median(ws):.2f} (n={len(xs)})")
bc = [h["band_coverage_pct"] for _, h in ph]
print("band coverage min", min(bc), "max", max(bc), "median", statistics.median(bc))
late = [(p["place"], p["horizons"][0]["first_scored_day"], p.get("first_target")) for p in pl if any(h["first_scored_day"] != "2016-07-01" for h in p["horizons"])]
print("late starts", late)
print("places named for held grids:", [p["place"] for p in pl if any(x in p["place"] for x in HELD)])
