"""Chain 975: the hosts of a fill that permission.md lists (a source whose terms need permission is listed, not used). Usage: hosts.py FILL [FILL ...]"""
import json
import re
import sys
from urllib.parse import urlparse
listed = open("docs/state/c975/permission.md", encoding="utf-8").read().lower()
hosts = set(re.findall(r"(?<![\w.@-])((?:[a-z0-9-]+\.)+[a-z]{2,})", listed))
for p in sys.argv[1:]:
    f = json.load(open(p, encoding="utf-8"))
    f.pop("permission", None)      # what the filler itself lists as shut
    urls = sorted(set(re.findall(r'"url": "([^"]+)"', json.dumps(f))))
    for u in urls:
        h = urlparse(u).netloc.lower().removeprefix("www.")
        hit = [x for x in hosts if h == x.removeprefix("www.") or h.endswith("." + x.removeprefix("www."))]
        if hit:
            line = next(l for l in listed.split("\n") if hit[0] in l)
            print(p.split("/")[-2], "|", u[:140], "|", line[:220])
