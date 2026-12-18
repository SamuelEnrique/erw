"""Chain 940 (session 26023): rows of a table whose status is "not stated" while their own sentence holds a stage word
(signed, agreement, contract, pipeline, request, study, energized, in service, LOI). Prints each with the words around
the figure, for a hand read. Reads CSV only."""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T = sys.argv[1]
STAGE = re.compile(r"\b(signed|agreements?|contract(?:s|ed)?|pipeline|requests?|stud(?:y|ies|ied)|energized|in service|online|letters? of intent|LOIs?|ESAs?|committed|commitments?|queue|negotiat\w+|discussions?)\b", re.I)
sent = {}
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
rows = [r for r in csv.DictReader(l for l in open(T + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#"))]
n = 0
for r in rows:
    if r["status"] != "not stated":
        continue
    s = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], ""))
    w = r["x_value_as_written"]
    i = s.find(w)
    win = s[max(0, i - 160): i + 160] if i >= 0 else s[:320]
    hits = sorted({m.group(1).lower() for m in STAGE.finditer(win)})
    if hits:
        n += 1
        print(f"N{n} {r['x_slug']} {r['event_date']} {r['mw']} [{w}] hits={hits}\n   W: {win}\n")
print("rows", n, "of", sum(r["status"] == "not stated" for r in rows), "not stated")
