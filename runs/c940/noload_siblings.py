"""Chain 940 (session 26023): the figures left out as "no load word beside the figure" whose sentence gave the table a
row, each printed in that sentence (one line a distinct window of text), so a list or slide item whose neighbour is load
can be read by eye. No request, no model.
    python -I runs/c940/noload_siblings.py TABLE_DIR
"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
EXT = "C:/Users/Shared/Documents/erw-c940/runs/c925/extract"
rd = lambda p: [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]
rows = rd(os.path.join(t, "large_load_utility_filings.csv"))
shas = {r["x_sentence_sha1"] for r in rows if r["x_sentence_sha1"]}
nt = [r for r in rd(os.path.join(t, "not_taken.csv")) if r["why"] == "no load word beside the figure"]
sents = {}
for f in glob.glob(os.path.join(EXT, "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sents.setdefault(d["doc_url"], []).append(d["sentence"])
seen, n = set(), 0
for r in nt:
    fig = r["figure"]
    pat = r"(?<![\d.,])" + re.escape(fig) + r"(?![\d])"
    for s in sents.get(r["doc_url"], []):
        if hashlib.sha1(s.encode("utf-8")).hexdigest() not in shas:
            continue
        m = re.search(pat, s)
        if not m:
            continue
        win = re.sub(r"\s+", " ", s[max(0, m.start() - 200):m.end() + 160])
        key = re.sub(r"\d", "", win)[:200] + fig
        if key in seen:
            break
        seen.add(key)
        n += 1
        print(f"S{n} {r['slug']} {r['filed']} [{fig}]\n   ...{win}...")
        break
print("distinct:", n, "of", len(nt))
