"""Chain 910 (session 23016): the thirty's b04 and its neighbours asked of the retail power answer (no model).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\ask_retail_back.py

The first is b04 as written; two more wordings; then near neighbours written before the answer was run on any.
"""
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

QUESTIONS = [
    "What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio?",
    "What did industrial customers in Texas pay per kWh for electricity in the past 12 months, compared with Arizona and Ohio?",
    "Over the trailing twelve months, what did industrial customers pay per kWh for electricity in Texas versus Arizona versus Ohio?",
    "What did industrial customers pay per kWh for electricity in Texas over the last twelve months?",
    # near neighbours
    "What did residential customers pay per kWh for electricity in California over the last six months?",
    "How much electricity was sold to commercial customers in Arizona over the last twelve months?",
    "What did industrial customers pay per kWh for electricity in Texas over the last 48 months?",
    "What did industrial customers pay per kWh for electricity in Texas over the last twelve months of 2024?",
    "What did industrial customers pay per kWh for electricity in Texas over the last year?",
    "What did industrial customers pay per kWh for electricity in Texas in each of the last twelve months?",
    "What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against New York?",
    "What did industrial customers pay per kWh for electricity in Texas in 2025?",
    "What did industrial customers pay per kWh for electricity in Texas?",
    "By how much did what industrial customers pay per kWh in Texas change over the last twelve months?",
]
for i, q in enumerate(QUESTIONS, 1):
    with tempfile.TemporaryDirectory() as out:
        c = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    rep = c.get("reproduced") or {}
    print(f"q{i:02d} {q}")
    print(f"    {c['id']} | reproduced {rep.get('python_all_matched')} ({len(rep.get('python') or [])} numbers)")
    if c["id"] == "research_refusal":
        print("    " + c["refusal"].split(" The questions it answers today:")[0][:420])
    else:
        print("    " + c["subtitle"])
        print("    WHY: " + c["why"][:900])
        print("    ANSWERS: " + c["answers"])
