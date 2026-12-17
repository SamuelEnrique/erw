"""Chain 940 (session 26023, C940-308): for quotations found in no raw document word for word (quote_raw.py's "none"),
look again with footnote marks ("(2)", "1", "b" after a figure or a word), bullet characters and brackets removed from
both, and "..." or "[...]" read as a gap. Prints: LOOSE (found once marks are removed, with the document's own words),
or NONE. No request, writes nothing.
    python -I runs/c940/quote_loose.py QUOTES.txt > runs/c940/probe_ns/quote_loose.out"""
import glob, gzip, html, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
qs = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
MARKS = re.compile(r"\(\d\)|\[\d\]|[\u25aa\u2022\u25e6\u2713\u27a2\u25a0\u25ba\uf0b7\u00ad\u2122\u00ae*]")
def norm(x, loose=False):
    x = x.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ").replace("\u2013", "-")
    if loose:
        x = MARKS.sub(" ", x)
        x = re.sub(r"(?<=[A-Za-z%)])(\d|[a-c])(?=\s)", " ", x)  # a footnote digit or letter glued to a word: "Load(2)", "MW b"
        x = re.sub(r"(?<=\d) (?:[a-c]|\d) (?=[A-Za-z])", " ", x)  # "~100 MW b signed", "226 GW and 1 projects"
        x = re.sub(r"\b[a-c]\b(?= signed| online)", " ", x, flags=re.I)
    return re.sub(r"\s+", " ", x).strip().lower()
def parts(q):
    q = re.sub(r"\[(?:\.\.\.|[^\]]{1,40})\]", " ... ", q)
    return [p for p in (norm(p, True) for p in re.split(r"\s*(?:\.\.\.|\u2026)\s*", q)) if p]
P = {q: parts(q) for q in qs}
hit = {q: None for q in qs}
for f in glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*")):
    try:
        b = gzip.open(f).read() if f.endswith(".gz") else open(f, "rb").read()
    except OSError:
        continue
    raw = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8", "replace"))))
    t = norm(raw, True)
    for q in qs:
        if hit[q] or not P[q]:
            continue
        if all(p in t for p in P[q]):
            k = norm(raw).find(norm(re.split(r"\s*(?:\.\.\.|\u2026)\s*", q)[0])[:18])
            hit[q] = os.path.basename(f) + (" :: " + raw[max(0, k):k + 200] if k >= 0 else "")
for q in qs:
    print(("LOOSE " if hit[q] else "NONE  ") + q + ("\n      " + hit[q] if hit[q] else ""))
