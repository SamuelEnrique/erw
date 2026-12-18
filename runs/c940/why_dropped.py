"""Chain 940 (session 26023): print the reader's rows and reasons for one kept sentence (by slug, filed and a few
words). No request, nothing written.  python -I runs/c940/why_dropped.py <slug> <filed> <words>"""
import importlib.util
import json
import os
import sys

C925 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("rows", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()
slug, filed, needle = sys.argv[1], sys.argv[2], sys.argv[3]
for ln in open(os.path.join(C925, "extract", slug + ".jsonl"), encoding="utf-8"):
    rec = json.loads(ln)
    if needle in rec["sentence"] and rec["filed"] == filed:
        out, skipped = R.rows_of(rec, OPS, UL, PAR)
        for r in out:
            print("ROW", r["x_value_as_written"], r["status"], r["x_stage_words"])
        for s in skipped:
            print("SKIP", s["figure"], "|", s["why"])
        print("---")
