"""Chain 940 (session 26023), after C940-277: rows whose stage words come from "the figure before it" where a bullet mark
that begins another statement lies between that figure and this one (the stage of another bullet's figure).
    python -I runs/c940/inherit_bullet_scan.py TABLE.csv > runs/c940/probe_ns/inherit_bullet_scan.out
"""
import csv, glob, hashlib, json, os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SENT = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        SENT[hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest()] = d["sentence"]
BUL = re.compile("[\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023]")
FIG = re.compile(r"\d[\d,.]*\+?\s*(?:MWs?|GWs?|megawatts?|gigawatts?)\b", re.I)
rows = [r for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#"))]
n, total, seen = 0, 0, collections.Counter()
for r in rows:
    if r["x_stage_basis"] != "the figure before it":
        continue
    total += 1
    s = SENT.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"]
    figs = list(FIG.finditer(s))
    own = [m for m in figs if m.group(0).replace(",", "").startswith(v.replace(",", ""))]
    if not own:
        continue
    m = own[0]
    prev = [f for f in figs if f.end() <= m.start()]
    if not prev:
        continue
    gap = s[prev[-1].end():m.start()]
    marks = [b for b in BUL.finditer(gap) if not re.match(r"\s*[A-Z][\w/&-]*(?: [\w/&-]+){0,3}:", gap[b.end():])]
    if marks:
        n += 1
        k = (r["x_slug"], re.sub(r"\d", "#", gap[-80:]))
        seen[k] += 1
        if seen[k] == 1:
            print(f"{r['x_slug']} {r['event_date']} {r['mw']} {r['status']} [{r['x_stage_words']}] | {prev[-1].group(0)} ...{gap[-160:]}{m.group(0)}")
print("rows with the stage of the figure before:", total, "; of them across a bullet:", n, "; distinct:", len(seen))
