"""Chain 940 (session 26023, C940-429): copies of one dropped sentence in other filings, settled two ways.

docs/state/c940/settled_dropped.csv gives each dropped sentence the draws took one verdict (C940-321). C940-321's
dropped_likes.out set side by side the reads of one sentence; it did not set one sentence beside its copies in other
filings (a release and its 8-K exhibit, a deck repeated each quarter, Fortis's 6-Ks repeating TEP's paragraph). This
groups the settled dropped sentences by company and text (lower case, digits masked as #, spaces folded), and prints
each group whose settled verdicts differ, with each verdict's basis. A second pass takes near copies: two sentences of
one company whose folded texts are at least 85% alike (difflib's ratio) and whose verdicts differ. A difference is then either a figure that
changed between copies (the digits are masked) or a verdict to correct. No request, no model.
    python -I runs/c940/probe_ids/dropped_copies.py > runs/c940/probe_ids/dropped_copies138.out
"""
import collections, csv, difflib, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
D = list(csv.DictReader(open("docs/state/c940/settled_dropped.csv", encoding="utf-8")))
fold = lambda s: re.sub(r"\d", "#", re.sub(r"\s+", " ", s.lower())).strip()

g = collections.defaultdict(list)
missing = 0
for d in D:
    text = sent.get(d["sha1"])
    if text is None:
        missing += 1
        continue
    g[(d["slug"], fold(text))].append((d, text))
multi = {k: v for k, v in g.items() if len(v) > 1}
n = 0
for (slug, _), ds in sorted(multi.items()):
    if len({d["verdict"] for d, _ in ds}) < 2:
        continue
    n += 1
    print(f"group {n}: {slug}, {len(ds)} copies")
    for d, text in sorted(ds, key=lambda x: x[0]["filed"]):
        print(f"   {d['sha1'][:16]} {d['filed']} {d['verdict']:12s} | {d['basis'][:170]}")
    print(f"      S: {re.sub(chr(10), ' ', ds[0][1])[:300]}")
print(f"\nsettled dropped sentences: {len(D)}; text not found in the extract: {missing}; "
      f"groups of copies (2 or more): {len(multi)}, holding {sum(len(v) for v in multi.values())} sentences; verdicts differ: {n}")

by_slug = collections.defaultdict(list)
for d in D:
    if d["sha1"] in sent:
        by_slug[d["slug"]].append((d, fold(sent[d["sha1"]])))
m = 0
for slug, items in sorted(by_slug.items()):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (a, ta), (b, tb) = items[i], items[j]
            if a["verdict"] == b["verdict"] or ta == tb:
                continue
            q = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
            if q.real_quick_ratio() < 0.85 or q.quick_ratio() < 0.85 or q.ratio() < 0.85:
                continue
            m += 1
            print(f"near pair {m}: {slug}, ratio {q.ratio():.2f}")
            for d in (a, b):
                print(f"   {d['sha1'][:16]} {d['filed']} {d['verdict']:12s} | {d['basis'][:170]}")
                print(f"      S: {re.sub(chr(10), ' ', sent[d['sha1']])[:260]}")
print(f"near pairs (85% alike or more) whose verdicts differ: {m}")
