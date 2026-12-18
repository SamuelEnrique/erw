"""Chain 940 (session 26023): sentences of the saved documents (runs/c925/raw) with a MW or GW figure and load words
("load", "demand", "customer" with "agreement", "pipeline", "contract", "request" or "service") that the extract left out
because neither they nor the two sentences before name large load by its key words. Prints them by company, for a hand
read. Reads the saved text only."""
import collections, glob, gzip, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import textutil  # noqa: E402
LOAD = re.compile(r"\b(?:load|demand)\b", re.I)
STAGE = re.compile(r"\b(?:agreements?|pipeline|contract(?:s|ed)?|requests?|electric service|letters? of intent|ESAs?)\b", re.I)
GEN = re.compile(r"\b(?:solar|wind|battery|storage|generat\w+|capacity resources?|PPAs?|power purchase|nuclear|turbine|plant|unit|RFP|peak (?:load|demand)|record|transmission line)\b", re.I)
by, seen = collections.Counter(), set()
out = []
for gz in sorted(glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*.txt.gz"))):
    slug = os.path.basename(os.path.dirname(gz))
    text = gzip.open(gz, "rt", encoding="utf-8").read()
    for ln in text.split("\n"):
        ss = textutil.sentences(ln)
        for i, s in enumerate(ss):
            if not textutil.FIG.search(s) or textutil.KEY.search(s) or any(textutil.KEY.search(c) for c in ss[max(0, i - 2):i]):
                continue
            if LOAD.search(s) and STAGE.search(s) and not GEN.search(s) and len(s) < 600:
                k = (slug, re.sub(r"\s+", " ", s))
                if k in seen:
                    continue
                seen.add(k); by[slug] += 1
                out.append(f"{slug} {os.path.basename(gz)[:40]} | {k[1][:400]}")
print("\n".join(out))
print("by company", by.most_common())
print("sentences", len(out))
