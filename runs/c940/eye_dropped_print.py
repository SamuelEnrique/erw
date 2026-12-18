"""Chain 940 (session 26023): print an eye-read draw's dropped sentences (EYE_DIR/dropped_60_sample.csv), each with
the figures in it and the reasons not_taken.csv gives for them in that document.
    python -I runs/c940/eye_dropped_print.py TABLE_DIR EYE_DIR. No request, no model."""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t, eye = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec)
why = {}


def norm(f):  # C940-379: "17+ GW" and "2.6GW" are listed as "17 GW" and "2.6 GW" (the "+" in x_qualifier)
    return re.sub(r"[\s+]", "", f).lower()


for r in csv.DictReader(ln for ln in open(os.path.join(t, "not_taken.csv"), encoding="utf-8") if not ln.startswith("#")):
    why.setdefault((r["doc_url"], r["figure"]), set()).add(r["why"][:70])
    why.setdefault((r["doc_url"], norm(r["figure"])), set()).add(r["why"][:70])
FIG = re.compile(r"(?<![\w.,$])[\d][\d.,]*\+?\s*(?:GW|MW|gigawatts?|megawatts?|GWs|MWs)\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:gigawatts?|megawatts?|GWs?|MWs?)\b", re.I)
for d in csv.DictReader(open(os.path.join(eye, "dropped_60_sample.csv"), encoding="utf-8")):
    rec = sent.get(d["sha1"], {}); s = re.sub(r"\s+", " ", rec.get("sentence", ""))
    figs = [m.group(0) for m in FIG.finditer(s)]
    print(f"D{d['n']} {d['slug']} {d['filed']} {rec.get('form')} figs={figs[:8]}")
    for f in dict.fromkeys(figs[:8]):
        print("    ", f, "->", "; ".join(sorted(why.get((d["doc_url"], f)) or why.get((d["doc_url"], norm(f)), {"(no reason recorded)"}))))
    m = FIG.search(s); j = m.start() if m else 0
    print("   W:", s[max(0, j - 220):j + 200])
    # C940-381: a window round each later figure too; the first figure's window had cut off ConEd's "growing from 6 to 50 MW"
    for m2 in list(FIG.finditer(s))[1:8]:
        if m2.start() > j + 200 - len(m2.group(0)):
            print("   w:", s[max(0, m2.start() - 160):m2.end() + 60])
