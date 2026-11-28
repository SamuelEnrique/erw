"""The Network view's public files: for each file, the grids whose hub prices
it carries and the first and last day each holds a value. Read only.
Usage: netprices.py SITE_PUBLIC_NETWORK_DIR"""
import glob
import json
import os
import sys

d = sys.argv[1]
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    data = json.load(open(f, encoding="utf-8"))
    hp = data.get("hub_prices")
    if not isinstance(hp, dict):
        continue
    keys = data.get("days") or data.get("hours") or []
    out = []
    for g, vals in sorted(hp.items()):
        idx = [i for i, v in enumerate(vals) if v is not None]
        if not idx:
            out.append("%s none" % g)
            continue
        a, b = idx[0], idx[-1]
        ka = keys[a] if a < len(keys) else a
        kb = keys[b] if b < len(keys) else b
        out.append("%s %s..%s (%d)" % (g, ka, kb, len(idx)))
    print(os.path.basename(f), "|", "; ".join(out))
