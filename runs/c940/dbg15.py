import importlib.util, json, os, sys
C925 = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("r", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
orig = R.is_load
def spy(words, before, after, prev=False):
    res = orig(words, before, after, prev)
    print("  is_load before=%r after=%r -> %r" % (before[-70:], after[:40], res))
    return res
R.is_load = spy
for slug, needle in [("aes", "Signed 2.5 GW of new agreements"), ("aes", "we signed 2.2 GW of new agreements with data center"),
                     ("brighthorizon", "toward completion of multiple definitive agreements")]:
    for ln in open(os.path.join(C925, "extract", slug + ".jsonl"), encoding="utf-8"):
        rec = json.loads(ln)
        if needle in rec["sentence"]:
            print(slug, rec["filed"], rec["sentence"][:200])
            out, sk = R.rows_of(rec, OPS, UL, PAR)
            for r in out: print("   ROW", r["x_value_as_written"], r["status"], r["x_stage_words"])
            for s in sk: print("   SKIP", s["figure"], s["why"])
            break
