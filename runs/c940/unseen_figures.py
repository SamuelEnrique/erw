"""Chain 940 (session 26023, after mend 109): every MW or GW token in the extract's sentences that the reader's figure
pattern does not see, by its form. Reads the extract only."""
import glob, json, os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925"))
import large_load_rows as R  # noqa: E402
TOK = re.compile(r"\d[\d.,]*\s*(?:-\s*)?(?:MW|GW|megawatt|gigawatt)[A-Za-z']*", re.I)
forms, ex = collections.Counter(), {}
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "extract", "*.jsonl"))):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        s = re.sub(r"\s+", " ", rec["sentence"])
        seen = {m.start(1) for m in R.FIG.finditer(s)} | {m.end() for m in R.FIG.finditer(s)}
        spans = [(m.start(), m.end()) for m in R.FIG.finditer(s)]
        for t in TOK.finditer(s):
            if any(a <= t.start() < b or a < t.end() <= b for a, b in spans):
                continue
            unit = re.search(r"(?:MW|GW|megawatt|gigawatt)[A-Za-z']*", t.group(0), re.I).group(0)
            if unit.lower() in ("mwh", "mwhs", "gwh", "gwhs", "mwac", "mwdc", "mw-day", "mwe"):
                continue
            k = (os.path.basename(f)[:-6], unit)
            forms[k] += 1
            ex.setdefault(k, s[max(0, t.start() - 70): t.end() + 50])
for k, v in forms.most_common():
    print(v, k, "|", ex[k])
