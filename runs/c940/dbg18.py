import importlib.util, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
C925 = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("r", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
orig = R.is_load
def spy(words, before, after, prev=False):
    res = orig(words, before, after, prev)
    if "2,700" in after[:12] or "2,700" in before[-12:] or "studies" in before[-60:]:
        print("  is_load before=%r after=%r -> %r" % (before[-90:], after[:40], res))
    return res
R.is_load = spy
for ln in open(os.path.join(C925, "extract", "firstenergy.jsonl"), encoding="utf-8"):
    rec = json.loads(ln)
    if "estimated at +2,700MW" in rec["sentence"] and rec["filed"] == "2024-11-08":
        out, sk = R.rows_of(rec, OPS, UL, PAR)
        for s in sk:
            if "2,700" in s["figure"]: print("SKIP", s)
        break
