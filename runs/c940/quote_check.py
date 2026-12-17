"""Chain 940 (session 26023, C940-308): every double-quoted passage of 12 characters or more in a section of the review page,
looked for in the extract's sentences and contexts (runs/c925/extract/*.jsonl), with spaces and quote marks evened out and
"..." read as a gap. Prints each quotation not found. No request, no model, writes nothing.
    python -I runs/c940/quote_check.py REVIEW.md "## Known limits" [END_HEADING] > runs/c940/probe_ns/quote_check.out
"""
import glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
page, start = sys.argv[1], sys.argv[2]
end = sys.argv[3] if len(sys.argv) > 3 else None
s = open(page, encoding="utf-8").read()
i = s.index(start)
j = s.index(end, i + 1) if end else len(s)
sec = s[i:j]
def norm(x):
    x = x.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")
    return re.sub(r"\s+", " ", x).strip().lower()
texts = []
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for l in open(f, encoding="utf-8"):
        d = json.loads(l)
        texts.append(norm(d.get("context", "") + " " + d["sentence"]))
for f in glob.glob(os.path.join(HERE, "..", "c900", "sec_pipe", "*.csv")):
    texts.append(norm(open(f, encoding="utf-8").read()))
big = "\n".join(texts)
qs = re.findall(r'(?:(?<=[\s(\[:;,])|^)"([^"\n]{12,}?)"(?=[\s).,;:\]]|$)', sec, re.M)  # an opening mark after a space or bracket, a closing one before one
miss = 0
for q in qs:
    parts = [norm(p) for p in re.split(r"\s*(?:\.\.\.|\u2026)\s*", q) if norm(p)]
    if all(p in big for p in parts):
        continue
    miss += 1
    print("NOT FOUND:", q)
print(f"quotations: {len(qs)}; not found: {miss}")
