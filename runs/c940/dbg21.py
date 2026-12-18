import importlib.util, json, os, sys, re
sys.stdout.reconfigure(encoding="utf-8")
C925 = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("r", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
orig_neg = R.negated
def spy_neg(*a, **k):
    res = orig_neg(*a, **k)
    if res: print("    negated ->", res, repr(a[1].group(0)) if len(a) > 1 and hasattr(a[1], "group") else "")
    return res
R.negated = spy_neg
for slug, filed, needle in [("aep", "2025-07-30", "firm financial commitments to add 24 gigawatts"), ("aep", "2025-07-30", "Customer agreements are secured for 24 gigawatts"),
                            ("nisource", "2026-10-28", "increases to 788 MW"), ("northwestern", "2025-02-13", "Load: 50 MW expected to grow to 250 MW")]:
    for ln in open(os.path.join(C925, "extract", slug + ".jsonl"), encoding="utf-8"):
        rec = json.loads(ln)
        if rec["filed"] == filed and needle in rec["sentence"]:
            print(slug, filed, needle)
            out, sk = R.rows_of(rec, OPS, UL, PAR)
            for r in out: print("  ROW", r["x_value_as_written"], r["status"], repr(r["x_stage_words"]), r["x_stage_basis"])
            break
