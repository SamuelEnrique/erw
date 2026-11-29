"""Session 11417: does today's board file carry any figure of a held or paused grid (ISO-NE, NYISO, MISO)?
Checks site/data/board.json rows (grid tag, at, code, id) with a non-null value, its week and spikes lists, and the
series files under site/public/board/s/ named for a held grid. Standard library only."""
import json
import os
import re

HELD = re.compile(r"nyiso|isone|iso-ne|iso_ne|\bmiso\b|n\.y\.c|internal_hub|indiana\.hub", re.I)
with open("site/data/board.json", encoding="utf-8") as f:
    b = json.load(f)
print("built", b.get("built"), "rows", len(b.get("rows", [])))
hits = []
for r in b.get("rows", []):
    tag = json.dumps({k: r.get(k) for k in ("id", "grid", "at", "code", "tags", "name")})
    if HELD.search(tag):
        vals = [r.get(k) for k in ("value", "v", "last", "close") if r.get(k) is not None]
        hits.append((r.get("id"), r.get("status"), bool(vals) or bool(r.get("spark"))))
print("rows naming a held grid:", len(hits), "with a value:", sum(1 for h in hits if h[2]))
for h in hits[:6]:
    print("  ", h)
for k in ("week", "spikes"):
    xs = b.get(k) or []
    print(k, len(xs), "held:", sum(1 for w in xs if HELD.search(json.dumps(w))))
d = "site/public/board/s"
if os.path.isdir(d):
    fs = [x for x in os.listdir(d) if HELD.search(x)]
    print("public series files named for a held grid:", len(fs), fs[:5])
