"""Chain 940 (session 26023): figures not taken for the reasons given, each with its sentence. Reads only.
    python -I runs/c940/nottaken_read.py NOT_TAKEN.csv "reason prefix" ["reason prefix" ...]"""
import csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T, WANT = sys.argv[1], sys.argv[2:]
E = {}
for fn in os.listdir("runs/c925/extract"):
    if fn.endswith(".jsonl"):
        for ln in open("runs/c925/extract/" + fn, encoding="utf-8"):
            r = json.loads(ln); E.setdefault((r["slug"], r["filed"], r["doc_url"]), []).append(r["sentence"])
n = 0
for r in csv.DictReader(l for l in open(T, encoding="utf-8") if not l.startswith("#")):
    if not any(r["why"].startswith(w) for w in WANT):
        continue
    n += 1
    f = r["figure"]; num = re.match(r"[\d.,]+", f)
    win = ""
    for s in E.get((r["slug"], r["filed"], r["doc_url"]), []):
        s = re.sub(r"\s+", " ", s)
        m = re.search(r"(?<![\d.,])" + re.escape(num.group(0) if num else f) + r"(?![\d])", s)
        if m and f.replace(" ", "")[:len(num.group(0)) + 1].rstrip("0123456789.,") in s[m.start():m.start() + 15].replace(" ", "") or m:
            win = s[max(0, m.start() - 170): m.end() + 110]
            break
    print(f"N{n} {r['slug']} {r['filed']} [{f}] {r['why'][:90]}\n   W: {win}")
