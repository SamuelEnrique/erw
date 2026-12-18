"""Chain 940 (session 26023): every figure not taken as "no load word beside the figure" (table60's not_taken.csv),
distinct by document and figure, printed in its sentence (the figure in [[ ]]). No request, no model.
    python -I runs/c940/read_noloadword.py TABLE_DIR"""
import csv, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
EXT = "C:/Users/Shared/Documents/erw-c940/runs/c925/extract"
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "not_taken.csv"), encoding="utf-8") if not ln.startswith("#"))
        if r["why"] == "no load word beside the figure"]
seen, out = set(), []
for r in rows:
    k = (r["doc_url"], r["figure"])
    if k not in seen:
        seen.add(k)
        out.append(r)
sents = {}
for r in out:
    if r["slug"] not in sents:
        sents[r["slug"]] = {}
        for f in glob.glob(os.path.join(EXT, f"{r['slug']}*.jsonl")):
            for ln in open(f, encoding="utf-8"):
                d = json.loads(ln)
                sents[r["slug"]].setdefault(d["doc_url"], []).append(d["sentence"])
print(len(rows), "rows,", len(out), "distinct by document and figure")
for i, r in enumerate(out, 1):
    fig = r["figure"]
    num = fig.split()[0]
    pat = r"(?<![\d.,])" + re.escape(num) + r"\s*" + (re.escape(fig.split()[1]) if len(fig.split()) > 1 else "")
    hit = [s for s in sents[r["slug"]].get(r["doc_url"], []) if re.search(pat, s)]
    line = "(not found in the extract)"
    if hit:
        s = re.sub(r"\s+", " ", hit[0])
        m = re.search(pat, s)
        line = s[max(0, m.start() - 200):m.start()] + "[[" + m.group(0) + "]]" + s[m.end():m.end() + 120]
    print(f"L{i} {r['slug']} {r['filed']} {fig} | {line}")
