"""Chain 940 (session 26023): figure sentences the extract leaves out because the key word comes only in the sentence
after (PPL's 28 February 2025 release: "in discussions with a variety of businesses that ... have the potential
generation need of up to 8,000 megawatts", then "required to serve this new economic development load"). Reads the
saved text in runs/c925/raw with the extractor's own sentence split, KEY and FIG. Reads only.
    python -I runs/c940/key_after_scan.py > runs/c940/probe_ns/key_after_scan.out
"""
import glob, gzip, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import textutil as T

n = 0
by = {}
for gz in sorted(glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*.txt.gz"))):
    slug = os.path.basename(os.path.dirname(gz))
    text = gzip.open(gz, "rt", encoding="utf-8").read()
    for ln in text.split("\n"):
        ss = T.sentences(ln)
        for i, s in enumerate(ss):
            if not T.FIG.search(s) or T.KEY.search(s):
                continue
            if any(T.KEY.search(c) for c in ss[max(0, i - 2):i]):
                continue  # in the extract already
            nxt = ss[i + 1] if i + 1 < len(ss) else ""
            if T.KEY.search(nxt):
                n += 1
                by[slug] = by.get(slug, 0) + 1
                print(f"{slug} {os.path.basename(gz)[:60]}\n   S: {re.sub(chr(10), ' ', s)[:260]}\n   N: {nxt[:200]}")
print("sentences with a figure whose key word is only in the next sentence:", n)
print(sorted(by.items(), key=lambda x: -x[1]))
