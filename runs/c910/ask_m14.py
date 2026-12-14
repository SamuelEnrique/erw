"""Chain 910: three questions asked of the queue outcomes answer after its lead-sentence mend (no model).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\ask_m14.py
"""
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

for q in ("Of the projects that have left the Southwest Power Pool's interconnection queue, what share of the MW reached operation?",
          "Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?",
          "Of the battery capacity that has left CAISO's interconnection queue, what share reached operation?"):
    with tempfile.TemporaryDirectory() as out:
        c = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    print("Q:", q)
    print("  ", c["id"], "| reproduced", (c.get("reproduced") or {}).get("python_all_matched"))
    print("  ", c.get("subtitle") or c.get("refusal", "")[:300])
