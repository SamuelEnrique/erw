"""Chain 910: the EXAMPLE question of each answer the mends touched, asked through the engine (no model): each must
still be answered by its own answer and reprinted by its Python file.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\ask_examples.py
"""
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

bad = 0
for name in ("q_queue_mw", "q_retail_power", "q_capacity_by_technology", "q_premium_years_count", "q_spot_price_years", "q_queue_outcomes"):
    mod = __import__(name)
    question = getattr(mod, "EXAMPLE", None) or "What did residential customers pay per kWh for electricity in Texas in 2025?"   # q_retail_power declares no EXAMPLE
    with tempfile.TemporaryDirectory() as out:
        c = engine.answer(question, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    ok = c["id"] == mod.NAME and (c.get("reproduced") or {}).get("python_all_matched") is True
    bad += not ok
    print(("ok   " if ok else "FAULT"), mod.NAME, "|", question)
    print("     ", (c.get("subtitle") or c.get("refusal") or "")[:260])
print("faults:", bad)
sys.exit(1 if bad else 0)
