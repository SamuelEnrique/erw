"""Chain 940 (session 26023): figures not taken as "not load: ..." whose sentence holds a load word (data center, large
load, hyperscaler, pipeline, load request, customer demand) within 100 characters before or 60 after the figure,
distinct by document and figure, printed with the window (the figure in [[ ]], the not-load word named), to be read by
eye: the case of eye read 21 N2. No request, no model.   python -I runs/c940/read_notload_near.py TABLE_DIR"""
import csv, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
EXT = "C:/Users/Shared/Documents/erw-c940/runs/c925/extract"
LOADW = re.compile(r"data[- ]?cent(?:er|re)s?|large[- ]load|hyperscal\w*|pipeline|load requests?|customer demand|new load|load growth", re.I)
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(t, "not_taken.csv"), encoding="utf-8") if not ln.startswith("#"))
        if r["why"].startswith("not load")]
sents, seen, n = {}, set(), 0
for r in rows:
    if r["slug"] not in sents:
        sents[r["slug"]] = {}
        for f in glob.glob(os.path.join(EXT, f"{r['slug']}*.jsonl")):
            for ln in open(f, encoding="utf-8"):
                d = json.loads(ln)
                sents[r["slug"]].setdefault(d["doc_url"], []).append(d["sentence"])
    fig = r["figure"].split()
    pat = r"(?<![\d.,])" + re.escape(fig[0]) + r"\s*" + (re.escape(fig[1]) if len(fig) > 1 else "")
    for s in sents[r["slug"]].get(r["doc_url"], []):
        s = re.sub(r"\s+", " ", s)
        m = re.search(pat, s)
        if not m:
            continue
        win_b, win_a = s[max(0, m.start() - 100):m.start()], s[m.end():m.end() + 60]
        if (LOADW.search(win_b) or LOADW.search(win_a)) and (r["doc_url"], r["figure"], r["why"]) not in seen:
            seen.add((r["doc_url"], r["figure"], r["why"]))
            n += 1
            print(f"X{n} {r['slug']} {r['filed']} {r['figure']} <{r['why'][10:]}> | {s[max(0, m.start() - 200):m.start()]}[[{m.group(0)}]]{s[m.end():m.end() + 120]}")
        break
print(f"{n} figures, of {len(rows)} not taken as not load", file=sys.stderr)
