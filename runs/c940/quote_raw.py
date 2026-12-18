"""Chain 940 (session 26023, C940-308): look for given quotations in every kept raw document (runs/c925/raw/*/*), tags
stripped, spaces and quote marks evened out, "..." a gap. Prints, for each quotation, the documents holding it, or the
nearest passage holding its first 25 characters. No request, writes nothing.
    python -I runs/c940/quote_raw.py QUOTES.txt > runs/c940/probe_ns/quote_raw.out"""
import glob, gzip, html, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
qs = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
def norm(x):
    x = x.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")
    return re.sub(r"\s+", " ", x).strip().lower()
parts = {q: [norm(p) for p in re.split(r"\s*(?:\.\.\.|\u2026)\s*", q) if norm(p)] for q in qs}
found = {q: [] for q in qs}
near = {q: [] for q in qs}
for f in glob.glob(os.path.join(HERE, "..", "c925", "raw", "*", "*")):
    try:
        b = gzip.open(f).read() if f.endswith(".gz") else open(f, "rb").read()
    except OSError:
        continue
    t = norm(html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8", "replace"))))
    for q in qs:
        if all(p in t for p in parts[q]):
            found[q].append(os.path.basename(f))
        elif len(near[q]) < 2:
            k = t.find(parts[q][0][:25])
            if k >= 0:
                near[q].append(os.path.basename(f) + " :: " + t[k:k + 220])
for q in qs:
    print("QUOTE:", q)
    print("   found in:", found[q][:4] if found[q] else "none")
    if not found[q]:
        for n in near[q]:
            print("   near:", n)
