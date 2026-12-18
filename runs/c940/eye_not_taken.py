"""Chain 940 (session 26023), eye read 21: a random draw of the figures the reader saw and did not take
(not_taken.csv), each printed in the sentence of the extract that holds it, so the reason can be read by eye.
    python -I runs/c940/eye_not_taken.py TABLE_DIR OUT_DIR [--seed N] [--n 60] [--exclude EARLIER_OUT_DIR,...]
No request, no model."""
import csv, glob, json, os, random, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, out = sys.argv[1], sys.argv[2]
a = sys.argv[3:]
seed = int(a[a.index("--seed") + 1]) if "--seed" in a else 94021
n = int(a[a.index("--n") + 1]) if "--n" in a else 60
EXT = "C:/Users/Shared/Documents/erw-c940/runs/c925/extract"
rows = list(csv.DictReader(ln for ln in open(os.path.join(t, "not_taken.csv"), encoding="utf-8") if not ln.startswith("#")))
if "--exclude" in a:  # session 26023 (eye read 40): leave out the figures of earlier draws
    seen = set()
    for exd in a[a.index("--exclude") + 1].split(","):
        seen |= {(x["slug"], x["filed"], x["figure"], x["doc_url"]) for x in csv.DictReader(open(os.path.join(exd, "not_taken_60.csv"), encoding="utf-8"))}
    rows = [r for r in rows if (r["slug"], r["filed"], r["figure"], r["doc_url"]) not in seen]
draw = random.Random(seed).sample(rows, min(n, len(rows)))
sents = {}
for r in draw:
    if r["slug"] not in sents:
        sents[r["slug"]] = {}
        for f in glob.glob(os.path.join(EXT, f"{r['slug']}*.jsonl")):
            for ln in open(f, encoding="utf-8"):
                d = json.loads(ln)
                sents[r["slug"]].setdefault(d["doc_url"], []).append(d["sentence"])
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "not_taken_60.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["n", "slug", "filed", "figure", "why", "doc_url", "verdict", "note"])
    for i, r in enumerate(draw, 1):
        w.writerow([i, r["slug"], r["filed"], r["figure"], r["why"], r["doc_url"], "", ""])
        fig = r["figure"].split()[0]
        pat = r"(?<![\d.,])" + re.escape(fig) + r"(?![\d])"
        hit = [s for s in sents[r["slug"]].get(r["doc_url"], []) if re.search(pat, s)]
        print(f"N{i} {r['slug']} {r['filed']} [{r['figure']}] why=<{r['why']}>")
        for s in hit[:1]:
            s = re.sub(r"\s+", " ", s)
            m = re.search(pat, s)
            print("   ..." + s[max(0, m.start() - 260):m.end() + 200] + "...")
        if not hit:
            print("   (no extract sentence of this document holds the figure)")
