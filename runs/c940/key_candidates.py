"""Chain 940 (session 26023): what each candidate key word would add to the extract. For each pattern, the figure
sentences outside the extract today that the pattern would keep (the pattern in the sentence or in one of the two
before it in its paragraph, the extractor's own rule), grouped by their words. Reads runs/c925/raw only.
    python -I runs/c940/key_candidates.py > runs/c940/probe_ns/key_candidates.out
"""
import collections, glob, gzip, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import textutil as T

CAND = {
    "new or expanding load": re.compile(r"new or expanding load", re.I),
    "potential load": re.compile(r"potential load", re.I),
    "new power or electric demand": re.compile(r"new (?:power|electric(?:ity)?) demand", re.I),
    "GW of energy demand": re.compile(r"(?:GWs?|gigawatts?) of energy demand", re.I),
    "datacenter (one word)": re.compile(r"datacent(?:er|re)s?", re.I),
}
found = {k: collections.OrderedDict() for k in CAND}
for gz in sorted(glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*.txt.gz"))):
    slug = os.path.basename(os.path.dirname(gz))
    for ln in gzip.open(gz, "rt", encoding="utf-8").read().split("\n"):
        ss = T.sentences(ln)
        for i, s in enumerate(ss):
            if not T.FIG.search(s):
                continue
            ctx = ss[max(0, i - 2):i]
            if T.KEY.search(s) or any(T.KEY.search(c) for c in ctx):
                continue
            for k, p in CAND.items():
                if p.search(s) or any(p.search(c) for c in ctx):
                    g = found[k].setdefault((slug, re.sub(r"\d", "#", s[:120])), [0, s])
                    g[0] += 1
for k, d in found.items():
    print(f"== {k}: {sum(v[0] for v in d.values())} sentences, {len(d)} distinct")
    for (slug, _), (c, s) in d.items():
        print(f"   {slug} x{c} | {s[:240]}")
