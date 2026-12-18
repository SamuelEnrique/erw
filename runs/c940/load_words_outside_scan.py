"""Chain 940 (session 26023): figure sentences outside the extract whose figure is followed within five words by "load"
or "demand" ("Adding 500 MW of new customer demand", mend 125, C940-274). Reads the saved text in runs/c925/raw with the
extractor's own sentence split, KEY and FIG; a sentence the extract keeps is skipped. Groups copies by their words.
Reads only.
    python -I runs/c940/load_words_outside_scan.py > runs/c940/probe_ns/load_words_outside.out
"""
import collections, glob, gzip, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import textutil as T

NEAR = re.compile(r"\b(?:MWs?|GWs?|megawatts?|gigawatts?)\b\s+(?:\S+\s+){0,4}?(?:loads?|demand)\b", re.I)
PEAK = re.compile(r"peak|record|all-time|system demand|coincident", re.I)
seen = collections.OrderedDict()
for gz in sorted(glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*.txt.gz"))):
    slug = os.path.basename(os.path.dirname(gz))
    for ln in gzip.open(gz, "rt", encoding="utf-8").read().split("\n"):
        ss = T.sentences(ln)
        for i, s in enumerate(ss):
            if not T.FIG.search(s) or T.KEY.search(s) or any(T.KEY.search(c) for c in ss[max(0, i - 2):i]):
                continue
            m = NEAR.search(s)
            if not m:
                continue
            k = (slug, re.sub(r"\d", "#", s[:120]))
            e = seen.setdefault(k, [0, s, m.group(0), bool(PEAK.search(s))])
            e[0] += 1
print("distinct figure sentences outside the extract with load or demand within five words of a figure:", len(seen),
      "; of them naming a peak, record or system demand:", sum(1 for v in seen.values() if v[3]))
for (slug, _), (c, s, w, pk) in seen.items():
    print(f"{slug} x{c}{' [peak]' if pk else ''} <{w}>\n   {s[:280]}")
