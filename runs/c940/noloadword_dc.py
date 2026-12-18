"""Chain 940 (session 26023): figures not taken for "no load word beside the figure" whose sentence (found in the
extract by its document and the figure as written) has a data-center or large-load word within 60 characters of the
figure. Each is printed with its window. No request, no model.
    python -I runs/c940/noloadword_dc.py TABLE_DIR"""
import collections, csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
X = "C:/Users/Shared/Documents/erw-c940/runs/c925/extract"
by = collections.defaultdict(list)
for fn in os.listdir(X):
    if fn.endswith(".jsonl"):
        for ln in open(os.path.join(X, fn), encoding="utf-8"):
            r = json.loads(ln)
            by[r["doc_url"]].append(r["sentence"])
W = re.compile(r"(?<!non-)(?<!non )data[- ]?cent\w*|hyperscal\w*|large[- ]loads?\b|LC&I", re.I)
n = 0
seen = set()
for r in csv.DictReader(open(os.path.join(t, "not_taken.csv"), encoding="utf-8")):
    if r["why"] != "no load word beside the figure":
        continue
    for s in by.get(r["doc_url"], []):
        for m in re.finditer(re.escape(r["figure"]), s):
            w = s[max(0, m.start() - 60):m.end() + 60]
            if W.search(w):
                k = (r["slug"], r["figure"], w)
                if k in seen:
                    continue
                seen.add(k)
                n += 1
                print(f"N{n} {r['slug']} {r['filed']} [{r['figure']}] <{re.sub(chr(10), ' ', w)}>")
print("figures", n)
