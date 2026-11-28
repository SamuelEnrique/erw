"""Session 11417: /forecast's "More hubs" picks the other hubs of a place by grid (moreHubs in site/lib/predictlines.ts:
the part of a hub id before the colon equals the place's own price hub's). The v9 files now say which places each hub
is shown for (shown_for). Do the two agree, place by place?"""
import glob
import json
import os

D = "site/data/predict"
own = {}
for p in sorted(glob.glob(os.path.join(D, "*.json"))):
    name = os.path.basename(p)[:-5]
    if not (name.startswith("region-") or name.startswith("ba-") or name.startswith("grid-")):
        continue
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    price = ((d.get("series") or {}).get("price") or {})
    if price.get("hub"):
        own[name] = price["hub"]
hubs = []
for fn in ("price_hubs.json", "rt_price.json"):
    with open(os.path.join(D, fn), encoding="utf-8") as f:
        hubs += [(fn, h["hub"], h.get("shown_for") or []) for h in json.load(f)["hubs"]]
print("places with an own price hub:", own)
bad = 0
for fn, hub, sf in hubs:
    by_grid = sorted(p for p, h in own.items() if h != hub and h.split(":")[0] == hub.split(":")[0])
    own_is = sorted(p for p, h in own.items() if h == hub)
    if sorted(set(by_grid) | set(own_is)) != sorted(sf):
        bad += 1
        print(f"  {fn} {hub}: page offers it on {by_grid} (own hub of {own_is}); shown_for {sf}")
print("hubs where the page's grid rule and shown_for differ:", bad, "of", len(hubs))
