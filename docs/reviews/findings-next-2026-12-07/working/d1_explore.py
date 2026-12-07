#!/usr/bin/env python3
"""D1, step 0: look at the real keys of the run files before counting anything. Reads only."""
import collections
import glob
import json
import os

W2 = "C:/Users/Shared/Documents/erw-w2"
ERW = "C:/Users/Shared/Documents/erw"
DEEP = W2 + "/runs/deep/2026-11-19"

print("== deep hunt: family files ==")
for folder in sorted(os.listdir(DEEP)):
    d = os.path.join(DEEP, folder)
    tops = [f for f in os.listdir(d) if f.endswith(".json") and not f.startswith("scan-deep-")]
    for t in tops:
        with open(os.path.join(d, t), encoding="utf-8") as f:
            j = json.load(f)
        keys = {k: (type(v).__name__, len(v) if isinstance(v, (list, dict, str)) else v) for k, v in j.items()}
        print(folder, t, keys)
        res = j.get("results", [])
        rk = collections.Counter()
        for r in res:
            rk.update(r.keys())
        print("   result keys:", dict(rk))
        reasons = collections.Counter()
        for r in res:
            x = r.get("reason", "(no reason)")
            x = x.split(":")[0] if x.startswith("failed") else x
            reasons[x] += 1
        print("   reasons:", dict(reasons))
    dj = sorted(f for f in os.listdir(d) if f.startswith("scan-deep-") and f.endswith(".json"))
    docs = os.path.join(d, "docs")
    print("   draft json files:", len(dj), "; docs folder:", os.path.isdir(docs),
          [(x, len(os.listdir(os.path.join(docs, x)))) for x in os.listdir(docs)] if os.path.isdir(docs) else "")

print()
print("== one draft row: keys ==")
one = sorted(glob.glob(DEEP + "/authorities/scan-deep-*.json"))[0]
with open(one, encoding="utf-8") as f:
    j = json.load(f)
print(one)
for k, v in j.items():
    s = json.dumps(v, ensure_ascii=False)
    print("  ", k, ":", s[:300])
if isinstance(j.get("card"), dict):
    print("   card keys:", list(j["card"].keys()))
    for k in ("hunt",):
        if k in j["card"]:
            print("   card.hunt:", json.dumps(j["card"][k], ensure_ascii=False)[:600])
if isinstance(j.get("flag"), dict):
    print("   flag:", json.dumps(j["flag"], ensure_ascii=False)[:800])

print()
print("== weekly hunt: hunt.json keys ==")
for day in sorted(os.listdir(ERW + "/runs/hunt")):
    p = ERW + "/runs/hunt/" + day + "/hunt.json"
    if not os.path.isfile(p):
        continue
    with open(p, encoding="utf-8") as f:
        j = json.load(f)
    keys = {k: (type(v).__name__, len(v) if isinstance(v, (list, dict, str)) else v) for k, v in j.items()}
    print(day, keys)
    for k, v in j.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            rk = collections.Counter()
            for r in v:
                rk.update(r.keys())
            print("   ", k, "item keys:", dict(rk))
