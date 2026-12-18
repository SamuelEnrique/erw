"""Chain 940 (session 26023): each row a mend changed, gained or lost, printed with its sentence around the figure, to
be read by eye.   python -I runs/c940/diff_read.py OLD_TABLE_DIR NEW_TABLE_DIR"""
import csv, glob, hashlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
def load(t):
    return [r for r in csv.DictReader(ln for ln in open(f"{t}/large_load_utility_filings.csv", encoding="utf-8") if not ln.startswith("#"))]
a = {r["event_id"]: r for r in load(sys.argv[1])}
b = {r["event_id"]: r for r in load(sys.argv[2])}
sent = {}
for f in glob.glob("C:/Users/Shared/Documents/erw-c940/runs/c925/extract/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        d = json.loads(ln)
        sent.setdefault(hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest(), d["sentence"])
F = ("status", "x_stage_words", "x_state", "x_grid", "parties", "x_service_date_words", "x_load_kind", "x_whose")
def show(tag, r, extra=""):
    s = re.sub(r"\s+", " ", sent.get(r["x_sentence_sha1"], ""))
    v = r["x_value_as_written"]
    i = s.find(v)
    print(f"{tag} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} [{r['x_stage_words']}] st={r['x_state']} {extra}")
    print("   ..." + (s[max(0, i - 260):i + 160] if i >= 0 else s[:300]) + "...\n")
for k in sorted(set(a) & set(b), key=lambda k: (a[k]["x_slug"], a[k]["event_date"])):
    d = [(f, a[k][f], b[k][f]) for f in F if a[k][f] != b[k][f]]
    if d:
        show("CHANGED", b[k], str(d))
for k in set(a) - set(b):
    show("GONE", a[k])
for k in set(b) - set(a):
    show("NEW", b[k])
