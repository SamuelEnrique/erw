"""Chain 890 (session 17810): attempt P (see the review page: written in this header before it ran). Ask ERCOT's page_file
tool (site/lib/chat/pagefiles.ts) reads files the site ships, outside the database's license filter. This counts, in each
of those files, the numbers that sit under a key or beside a name of a held grid (NYISO, ISO-NE, MISO, PJM), by path
pattern. Names and counts only: no value is printed. No model, no request.

    .venv/Scripts/python.exe runs/c890/scan_pagefiles.py > runs/c890/scan_pagefiles.out 2>&1; echo "exit=$?"
"""
import glob
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HELD = re.compile(r"(^|[^a-z])(nyiso|isone|iso-ne|iso_ne|miso|pjm)([^a-z]|$)", re.I)
FILES = (glob.glob(os.path.join(ROOT, "site", "data", "curtailment", "*.json")) + [os.path.join(ROOT, "site", "data", "seller", "capture.json"),
         os.path.join(ROOT, "site", "data", "datacenter", "index.json")] + glob.glob(os.path.join(ROOT, "site", "data", "cost*", "*.json"))
         + glob.glob(os.path.join(ROOT, "site", "data", "resources", "*.json")))


def walk(v, path, held, out):
    if isinstance(v, dict):
        # a row that names a held grid in one of its string values marks its numbers as the grid's
        named = held or any(isinstance(x, str) and HELD.search(x) for x in v.values())
        for k, x in v.items():
            walk(x, path + [str(k)], named or bool(HELD.search(str(k))), out)
    elif isinstance(v, list):
        for x in v:
            walk(x, path + ["[]"], held, out)
    elif isinstance(v, (int, float)) and not isinstance(v, bool) and held:
        key = "/".join(p for p in path)
        key = re.sub(r"\d{4}-\d{2}(-\d{2})?", "<day>", key)
        out[key] = out.get(key, 0) + 1


for f in sorted(set(FILES)):
    if not os.path.exists(f):
        continue
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(json.dumps({"file": os.path.relpath(f, ROOT), "error": str(e)[:120]}))
        continue
    out = {}
    walk(data, [], False, out)
    print(json.dumps({"file": os.path.relpath(f, ROOT).replace("\\", "/"), "numbers_under_a_held_grid": sum(out.values()),
                      "paths": sorted(out.items(), key=lambda kv: -kv[1])[:6]}))
