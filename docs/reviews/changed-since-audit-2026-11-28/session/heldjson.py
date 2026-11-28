"""Walk a JSON page file and print every path whose key or id names a held or
paused grid, with what sits under it (numbers counted). Read only.
Usage: heldjson.py FILE [FILE...]"""
import json
import re
import sys

PAT = re.compile(r"(?i)(isone|iso-ne|nyiso|miso)")


def nums(x):
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return 1
    if isinstance(x, dict):
        return sum(nums(v) for v in x.values())
    if isinstance(x, list):
        return sum(nums(v) for v in x)
    return 0


def walk(x, path, out):
    if isinstance(x, dict):
        ident = str(x.get("id", "")) + " " + str(x.get("grid", "")) + " " + str(x.get("iso", ""))
        if PAT.search(ident):
            out.append((path + "[id=" + ident.strip() + "]", nums(x), json.dumps(x)[:220]))
            return
        for k, v in x.items():
            if PAT.search(str(k)):
                out.append((path + "." + str(k), nums(v), json.dumps(v)[:220]))
            else:
                walk(v, path + "." + str(k), out)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, path + "[%d]" % i, out)


for f in sys.argv[1:]:
    data = json.load(open(f, encoding="utf-8"))
    out = []
    walk(data, "", out)
    print("==", f, len(out), "paths")
    for p, n, s in out[:40]:
        print("  ", p, "numbers=%d" % n, s)
