"""Chain 940 (session 26023): rows whose company is "named" in the sentence, where another company of the same parent
(by EIA-861 name or alias, through the reader's companies()) is named nearer the figure than the row's own company.
Each is printed with both names and the window. No request, no model.
    python -I runs/c940/named_nearest.py TABLE_DIR"""
import csv, hashlib, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("llr_probe2", os.path.join(HERE, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
ops, ul, par = R.companies()
t = sys.argv[1]
X = os.path.join(HERE, "extract")
S = {}
for fn in os.listdir(X):
    if fn.endswith(".jsonl"):
        for ln in open(os.path.join(X, fn), encoding="utf-8"):
            s = json.loads(ln)["sentence"]
            S[hashlib.sha1(s.encode("utf-8")).hexdigest()] = s
n = 0
seen = set()
stat = {"named": 0, "found": 0, "own found": 0}
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if r["x_utility_basis"] != "named" or not r["x_sentence_sha1"]:
        continue
    s = S.get(r["x_sentence_sha1"], "")
    m = re.search(r"(?<![\d.,])" + re.escape(r["x_value_as_written"]) + r"(?!\d)", s)
    if not m:
        continue
    a = m.start()
    stat["named"] += 1
    best = {}
    for name, al, st, ba, *_ in ops.get(r["x_slug"], []):
        for w in [name] + al:
            if len(w) < 3:
                continue
            for mm in re.finditer(r"(?<![\w&])" + re.escape(w) + r"(?![\w&])", s):
                d = abs(mm.start() - a)
                if name not in best or d < best[name][0]:
                    best[name] = (d, w)
    if not best:
        continue
    stat["found"] += 1
    stat["own found"] += r["parties"] in best
    near = min(best.items(), key=lambda kv: kv[1][0])
    if near[0] != r["parties"] and r["parties"] in best and best[r["parties"]][0] > near[1][0] + 10:
        k = (r["x_slug"], r["parties"], near[0], r["mw"])
        if k in seen:
            continue
        seen.add(k)
        n += 1
        print(f"C{n} {r['x_slug']} {r['event_date']} {r['mw']} named={r['parties']} nearer={near[0]} ({near[1][1]}) <{re.sub(chr(10), ' ', s[max(0, a - 150):a + 60])}>")
print("rows", n, stat)
