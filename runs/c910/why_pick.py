"""Chain 910: for each question of a text file (one a line), the answer the engine picks and why, and the first sentence
or the refusal it then gives (no model).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\why_pick.py <questions.txt>
"""
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

for q in open(sys.argv[1], encoding="utf-8").read().splitlines():
    q = q.strip()
    if not q or q.startswith("#"):
        continue
    mod, why = engine.pick(q)
    print("Q:", q)
    print("   pick:", mod.NAME if mod else None, "|", str(why)[:300])
    with tempfile.TemporaryDirectory() as out:
        c = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    print("   ", c["id"], "| reproduced", (c.get("reproduced") or {}).get("python_all_matched"))
    print("   ", (c.get("subtitle") or c.get("refusal", "").split(" The questions it answers today:")[0])[:600])
