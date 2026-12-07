"""D7, step 0: the real keys of the weekly hunt's last run file and of its two drafts. Reads only; prints."""
import io
import json

HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/"
d = json.load(io.open(HUNT + "hunt.json", encoding="utf-8"))
print("top keys:", list(d.keys()))
for k, v in d.items():
    if k != "results":
        print(" ", k, "=", json.dumps(v, ensure_ascii=False)[:1500])
rows = d["results"]
print("rows:", len(rows))
keysets = {}
for r in rows:
    keysets.setdefault(tuple(r.keys()), []).append(r["key"])
for ks, who in keysets.items():
    print(len(who), "rows with keys", ks)
    print("   e.g.", who[:3])
print()
print("first row with a claim, whole:")
print(json.dumps(next(r for r in rows if "passed" in r), indent=1, ensure_ascii=False))
print()
print("the drafted rows, whole:")
for r in rows:
    if r.get("drafted"):
        print(json.dumps(r, indent=1, ensure_ascii=False))
for did in ("scan-hunt-b0e45172c6b7", "scan-hunt-cff83bb684c8"):
    print("=" * 100)
    print(did)
    for ext in (".csv", "_caption.txt", ".py", ".do"):
        print("-" * 30, ext)
        print(io.open(HUNT + did + ext, encoding="utf-8").read())
    c = json.load(io.open(HUNT + did + ".json", encoding="utf-8"))
    print("-" * 30, ".json keys:", list(c.keys()))
    print(json.dumps(c, indent=1, ensure_ascii=False))
