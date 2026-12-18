"""Chain 940 (session 26023): figure sentences the extract leaves out because a page break cut their sentence, the key
word being on the page before (NiSource's 10-K of 11 February 2026: "... increasing annually to" / "42" / "Table of
Contents" / "NISOURCE INC." / "ITEM 7. ..." / "2,400 MW by the end of 2032"). A line is a continuation when the last
line of text before it, skipping up to 8 short lines (a page number, "Table of Contents", a running head), ends without
. ! ? : and the line itself starts in lower case or with a figure. Reads the saved text in runs/c925/raw with the
extractor's own sentence split, KEY and FIG. Reads only.
    python -I runs/c940/page_break_scan.py > runs/c940/probe_ns/page_break_scan.out
"""
import glob, gzip, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "c925"))
import textutil as T

HEAD = re.compile(r"^(\d{1,3}|Table of Contents|.{0,120}(INC|CORP|COMPANY|CORPORATION|LLC)\.?|ITEM \d.*|PART [IV]+.*|.*\(continued\)|[A-Z0-9 ,.&'()-]{0,120})$")
n = 0
by = {}
for gz in sorted(glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*.txt.gz"))):
    slug = os.path.basename(os.path.dirname(gz))
    lines = gzip.open(gz, "rt", encoding="utf-8").read().split("\n")
    for j, ln in enumerate(lines):
        s = ln.strip()
        if not s or not (s[0].islower() or T.FIG.match(s)):
            continue
        first = T.sentences(s)[0] if T.sentences(s) else ""
        if not T.FIG.search(first) or T.KEY.search(first):
            continue
        k, skipped = j - 1, 0
        while k >= 0 and skipped <= 8 and (not lines[k].strip() or HEAD.match(lines[k].strip())):
            k -= 1
            skipped += 1
        if k < 0 or skipped == 0 or skipped > 8:
            continue
        prev = lines[k].strip()
        if re.search(r"[.!?:]\s*$", prev):
            continue
        tail = T.sentences(prev)[-2:]
        if not any(T.KEY.search(x) for x in tail):
            continue
        n += 1
        by[slug] = by.get(slug, 0) + 1
        print(f"{slug} {os.path.basename(gz)[:70]}\n   BEFORE: ...{prev[-220:]}\n   AFTER:  {first[:220]}")
print("figure sentences cut by a page break from a key word before it:", n)
print(sorted(by.items(), key=lambda x: -x[1]))
