"""Chain 940 (session 26023, after eye read 75's D28): figures left out only as "not load: X" where the nearest X lies in
another bullet than the figure (a slide's bullets run together), and the figure's own bullet says load, demand, requests,
submissions or pipeline. Such a figure may be load lost. Reads only.
    python -I runs/c940/notload_other_bullet.py TABLE_DIR"""
import collections, csv, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); C925 = os.path.join(HERE, "..", "c925")
BULLET = re.compile("[\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023\u2713]|(?:^|\\s)- ")
LOADW = re.compile(r"\b(?:load|demand|requests?|submissions?|pipeline|data cent(?:er|re)s?)\b", re.I)
docs = collections.defaultdict(list)
for f in glob.glob(os.path.join(C925, "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        docs[d["doc_url"]].append(d["sentence"])
nt = [r for r in csv.DictReader(ln for ln in open(os.path.join(sys.argv[1], "not_taken.csv"), encoding="utf-8") if not ln.startswith("#"))]
by = collections.defaultdict(list)
for r in nt:
    by[(r["doc_url"], r["figure"])].append(r["why"])
out = []
for (url, fig), whys in by.items():
    reasons = {w for x in whys for w in x.split("; ")}
    if not reasons or not all(w.startswith("not load: ") for w in reasons):
        continue
    trig = [w[len("not load: "):] for w in reasons]
    for s in docs.get(url, []):
        for m in re.finditer(re.escape(fig), s):
            p = m.start()
            tp = [t.start() for w in trig for t in re.finditer(re.escape(w), s, re.I)]
            if not tp:
                continue
            q = min(tp, key=lambda t: abs(t - p))
            a, b = sorted((q, p))
            if not BULLET.search(s[a:b]):
                continue
            bl = [x.end() for x in BULLET.finditer(s)]
            lo = max([0] + [x for x in bl if x <= p]); hi = min([len(s)] + [x.start() for x in BULLET.finditer(s) if x.start() > p])
            own = s[lo:hi]
            if LOADW.search(own):
                out.append((url, fig, "; ".join(sorted(reasons)), own.strip()[:200]))
            break
print(len(out), "figures left out as not load by a word in another bullet, whose own bullet says load")
for url, fig, why, own in sorted(set(out)):
    print(f"{fig} | {why} | {url[-60:]}")
    print("   own bullet:", own)
