"""Chain 940 (session 26023): rows with both a state and a grid where no company of the parent, by EIA-861
(docs/state/c925/operating_companies.csv, through the reader's companies()), is in that state with that balancing
authority. ERCOT, an ISO's name and the like are left to the sentence, and printed apart. No request, no model.
    python -I runs/c940/grid_state.py TABLE_DIR"""
import collections, csv, importlib.util, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("llr_probe", os.path.join(HERE, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
ops, ul, par = R.companies()
t = sys.argv[1]
c = collections.Counter()
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if not (r["x_state"] and r["x_grid"]):
        continue
    pairs = {(s, b) for name, al, st, ba, *_ in ops.get(r["x_slug"], []) for s in st for b in ba}
    if (r["x_state"], r["x_grid"]) in pairs:
        c["match"] += 1
        continue
    key = (r["x_slug"], r["x_state"], r["x_grid"], r["x_grid_basis"][:60], r["x_state_basis"][:60])
    c[key] += 1
for k, v in sorted(c.items(), key=lambda kv: str(kv[0])):
    print(v, k)
