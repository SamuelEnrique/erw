"""Chain 970: every tool's address with one choice that does not exist, in three forms; four lists for browser_scan.mjs."""
import json
from urllib.parse import urlsplit, parse_qsl, urlencode
j = json.load(open("runs/c970/pagelist.json", encoding="utf-8")); keys = {}
for p in dict.fromkeys(j["pages"] + j["internal"]):
    u = urlsplit(p)
    for k, v in parse_qsl(u.query): keys.setdefault(u.path, {}).setdefault(k, v)
out = []
for path, ks in sorted(keys.items()):
    for k, v in ks.items():
        rest = {a: b for a, b in ks.items() if a != k} if len(ks) < 4 else {}
        third = "-1" if v.replace(".", "").isdigit() else "2099-01-01" if v[:2] == "20" else "a'b<c"
        for bad in ("zzz", "", third): out.append(path + "?" + urlencode(dict(rest, **{k: bad})))
out = list(dict.fromkeys(out)); print(len(keys), "paths;", len(out), "addresses")
for i in range(4): open(f"runs/c970/bad_{i}.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out[i::4]) + "\n")
