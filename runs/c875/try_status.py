"""Chain 875: read the NRC's two uprate status lists as they stand today, through the thesis pages module (robots.txt
first and obeyed, one plain GET each, the ceilings of pages.py). Prints each page's record and the head of its text.
Usage: try_status.py OUT.json URL [URL ...]."""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import pages as pg  # noqa: E402

out, urls = sys.argv[1], sys.argv[2:]
store = {"pages": {}, "robots": {}}
tally = pg.fetch_run(store, urls, "c875-status", "2026-12-11", log=print)
print({k: tally[k] for k in ("requested", "fetched", "failed", "robots_disallowed", "robots_unreadable", "requests")})
for u in urls:
    p = store["pages"].get(u) or {}
    t = p.get("text") or ""
    print("==", u, p.get("state"), p.get("final_url") or p.get("url_final") or "", len(t))
    print(t[:2500])
json.dump(store, open(out, "w", encoding="utf-8"), indent=1, default=str)
