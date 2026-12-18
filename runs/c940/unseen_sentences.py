"""Chain 940 (session 26023, after mends 109 and 110): sentences of the saved documents (runs/c925/raw) that the
extract left out because their only MW or GW figure has a footnote mark set on its unit, though they name large load
(or a sentence two before does). Reads the saved text only."""
import glob, gzip, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import textutil  # noqa: E402
import large_load_rows as R  # noqa: E402
n = 0
for gz in sorted(glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*.txt.gz"))):
    text = gzip.open(gz, "rt", encoding="utf-8").read()
    for ln in text.split("\n"):
        ss = textutil.sentences(ln)
        for i, s in enumerate(ss):
            if textutil.FIG.search(s) or not R.FIG.search(s):
                continue
            ctx = ss[max(0, i - 2):i]
            if textutil.KEY.search(s) or any(textutil.KEY.search(c) for c in ctx):
                n += 1
                m = R.FIG.search(s)
                print(n, os.path.basename(os.path.dirname(gz)), os.path.basename(gz)[:50], "|", re.sub(r"\s+", " ", s[max(0, m.start() - 150): m.end() + 120]))
print("sentences", n)
