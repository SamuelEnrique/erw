"""Chain 940 (session 26023): figures left out as "not load: ..." whose own words right after them say load or demand
("2 GW of new load", "300 MW of data center demand"). Reads only."""
import csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
E = {}
for fn in os.listdir("runs/c925/extract"):
    if fn.endswith(".jsonl"):
        for ln in open("runs/c925/extract/" + fn, encoding="utf-8"):
            r = json.loads(ln); E.setdefault((r["slug"], r["filed"], r["doc_url"]), []).append(re.sub(r"\s+", " ", r["sentence"]))
OWN = re.compile(r"\s*(?:\)|\s)*(?:of\s+)?(?:(?:new|additional|incremental|contracted|committed|potential|projected|forecasted|expected|peak|large|data[- ]center|customer|electric|electricity|AI|hyperscale\w*)\s+){0,4}(?:load|demand)\b", re.I)
n = 0; seen = set()
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if not r["why"].startswith("not load"):
        continue
    f = r["figure"]
    for s in E.get((r["slug"], r["filed"], r["doc_url"]), []):
        for m in re.finditer(r"(?<![\d.,$])" + re.escape(f) + r"(?![\d])", s):
            if OWN.match(s[m.end():m.end() + 60]):
                k = (r["slug"], f, s[max(0, m.start() - 100):m.end() + 80])
                if k in seen:
                    continue
                seen.add(k); n += 1
                print(f"L{n} {r['slug']} {r['filed']} [{f}] {r['why'][:60]}\n   W: {k[2]}")
print("found", n)
