import importlib.util, json, os, sys, re
sys.stdout.reconfigure(encoding="utf-8")
C925 = "C:/Users/Shared/Documents/erw-c940/runs/c925"
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("r", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
for filed, needle in [("2024-02-22", "the data center requires 180 megawatts"), ("2026-05-07", "Approximately 50 MW of the incremental data center load is currently online")]:
    for ln in open(os.path.join(C925, "extract", "mdu.jsonl"), encoding="utf-8"):
        rec = json.loads(ln)
        if rec["filed"] == filed and needle in rec["sentence"]:
            print(filed, "CTX:", re.sub(r"\s+", " ", rec["context"])[:700])
            print("S:", rec["sentence"][:300])
            out, sk = R.rows_of(rec, OPS, UL, PAR)
            for r in out: print("  ROW", r["x_value_as_written"], r["status"], r["x_stage_words"], r["x_stage_basis"])
            break
