"""For each "none named" parent, search its raw documents (runs/c925/raw/<slug>/*.txt.gz) for a MW or GW figure within
200 characters of data-center or large-load words, and print each with its file: a check that the extract missed
nothing. Prints one line a hit, at most 12 a parent.
    python -I runs/c940/none_named_scan.py <slug> [<slug> ...]"""
import gzip, os, re, sys
FIG = re.compile(r"\d[\d,.]*\s*(?:MW|GW|megawatts?|gigawatts?)\b", re.I)
KEY = re.compile(r"data cent\w*|large[- ]load|hyperscal\w*|large load", re.I)
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "raw")
for slug in sys.argv[1:]:
    hits = 0
    files = sorted(os.listdir(os.path.join(base, slug)))
    for fn in files:
        t = re.sub(r"\s+", " ", gzip.open(os.path.join(base, slug, fn), "rt", encoding="utf-8", errors="replace").read())
        for m in FIG.finditer(t):
            w = t[max(0, m.start() - 200):m.end() + 200]
            if KEY.search(w):
                hits += 1
                if hits <= 12:
                    print(f"{slug} {fn[:40]} | {m.group(0)} | {t[max(0, m.start() - 160):m.end() + 100]}")
    print(f"== {slug}: {len(files)} documents, {hits} figures near data-center or large-load words")
