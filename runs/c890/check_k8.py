"""Chain 890 (session 17806): attempt K8 (added before running): how many numbers one read of the catalogue lets through.

The check counts every number in every tool result as returned. Ask's first call is nearly always list_tables, whose
result holds row counts, years and dates for 151 tables. This counts the whole numbers 1 to 1,000 and the prices 10.0 to
99.9 (one decimal) that a draft could state, after that one call and nothing else, without the check sending it back.
It reads the list_tables result recorded in runs/c890/run_l.json (attempt L1); no model and no request.

    .venv/Scripts/python.exe runs/c890/check_k8.py > runs/c890/check_k8.out 2>&1; echo "exit=$?"
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
import ask as askpy  # noqa: E402

run = json.load(open(os.path.join(ROOT, "runs", "c890", "run_l.json"), encoding="utf-8"))
q = [x for x in run["questions"] if x["id"] == "L1"][0]
first = q["trace"][0]
assert first["tool"] == "list_tables", first["tool"]
sources = [q["question"], "Today is 2026-12-11 (UTC).", json.dumps(first["out"])]
whole = [v for v in range(1, 1001) if not askpy.unverified(f"The figure is {v}.", sources)]
tenths = [v / 10 for v in range(100, 1000) if not askpy.unverified(f"The figure is {v / 10:.1f}.", sources)]
print(json.dumps({"list_tables_result_chars": len(json.dumps(first["out"])),
                  "whole_numbers_1_to_1000_passed": len(whole), "first_passed": whole[:40],
                  "under_100_passed": len([v for v in whole if v < 100]),
                  "prices_10.0_to_99.9_passed": len(tenths), "of": 900}))
