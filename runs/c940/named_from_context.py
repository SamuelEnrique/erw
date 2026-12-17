"""Chain 940 (session 26023, after mend 123): every row of the generic reader whose company is named only in the text
before the figure (no name of it in the sentence), with that text's end, to read by eye. No request.
    python -I runs/c940/named_from_context.py"""
import glob, importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__)); C925 = os.path.join(HERE, "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("R", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
ops, ul, par = R.companies()
n = 0
for f in sorted(glob.glob(os.path.join(C925, "extract", "*.jsonl"))):
    slug = os.path.basename(f)[:-6]
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        rs, _ = R.rows_of(rec, ops, ul, par)
        for x in rs:
            if x["x_utility_basis"] != "named":
                continue
            al = [w for name, a, st, ba, num in ops.get(slug, []) if name == x["parties"] for w in [name] + a if len(w) >= 3]
            if any(re.search(r"(?<![\w&])" + re.escape(w) + r"(?![\w&])", rec["sentence"]) for w in al):
                continue
            n += 1
            print(f"{slug} {rec['filed']} {rec['form']} {x['mw']} {x['status']} -> {x['parties']} ({x['x_state']}, {x['x_grid']})")
            print("   S:", rec["sentence"][:220])
            print("   C:", rec["context"][-260:])
print(n, "rows named only from the text before")
