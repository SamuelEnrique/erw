"""Chain 940 (session 26023): rows given to the parent while an operating company of that parent is named within 150
characters of the figure. Reads only."""
import csv, hashlib, importlib.util, json, os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
HERE = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("llr_pbn", os.path.join(HERE, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
ops, ul, par = R.companies()
S = {}
for fn in os.listdir(HERE + "/extract"):
    if fn.endswith(".jsonl"):
        for ln in open(os.path.join(HERE, "extract", fn), encoding="utf-8"):
            s = json.loads(ln)["sentence"]; S[hashlib.sha1(s.encode("utf-8")).hexdigest()] = s
c = collections.Counter(); out = {}
for r in csv.DictReader(l for l in open(sys.argv[1], encoding="utf-8") if not l.startswith("#")):
    if r["x_utility_basis"] != "the parent" or not r["x_sentence_sha1"]:
        continue
    c["parent"] += 1
    s = re.sub(r"\s+", " ", S.get(r["x_sentence_sha1"], ""))
    m = re.search(r"(?<![\d.,])" + re.escape(r["x_value_as_written"]) + r"(?!\d)", s)
    if not m:
        continue
    w = s[max(0, m.start() - 150): m.end() + 150]
    names = set()
    for name, al, st, ba, *_ in ops.get(r["x_slug"], []):
        if len(ops.get(r["x_slug"], [])) < 2:
            continue  # a parent with one company: its name is the parent's
        for x in [name] + al:
            if len(x) >= 3 and re.search(r"(?<![\w&])" + re.escape(x) + r"(?![\w&])", w):
                names.add(name)
    if names:
        c["named near"] += 1
        k = (r["x_slug"], r["x_value_as_written"], tuple(sorted(names)), w[:260])
        out.setdefault(k, []).append(r["event_date"])
for i, (k, ds) in enumerate(sorted(out.items()), 1):
    print(f"P{i} {k[0]} {k[1]} {list(k[2])} dates={','.join(ds)}\n   W: {k[3]}")
print(dict(c), "distinct", len(out))
