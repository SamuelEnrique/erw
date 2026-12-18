"""Chain 940 (session 26023): every figure left out as no load word beside the figure, with the words around it, distinct. Reads only."""
import csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
E = {}
for fn in os.listdir("runs/c925/extract"):
    if fn.endswith(".jsonl"):
        for ln in open("runs/c925/extract/" + fn, encoding="utf-8"):
            r = json.loads(ln); E.setdefault((r["slug"], r["filed"], r["doc_url"]), []).append(re.sub(r"\s+", " ", r["sentence"]))
seen = {}
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if not r["why"].startswith("no load word beside the figure"):
        continue
    f = r["figure"]
    for s in E.get((r["slug"], r["filed"], r["doc_url"]), []):
        m = re.search(r"(?<![\d.,$])" + re.escape(f) + r"(?![\d])", s)
        if m:
            w = s[max(0, m.start() - 70):m.end() + 45]
            k = (r["slug"], re.sub(r"\d{4}", "", w)[:120])
            seen.setdefault(k, [r["slug"], f, w, 0]); seen[k][3] += 1
            break
for i, (k, v) in enumerate(sorted(seen.items()), 1):
    print(f"T{i} {v[0]} [{v[1]}] x{v[3]} | {v[2]}")
print("distinct", len(seen))
