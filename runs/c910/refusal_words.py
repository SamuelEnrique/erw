"""Chain 910: for each question of a text file (one a line), the refusal's own words when the engine refuses it (no model).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\refusal_words.py <questions.txt>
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
    with tempfile.TemporaryDirectory() as out:
        c = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=False, log=lambda *a: None)
    if c["id"] == "research_refusal":
        print("Q:", q)
        print("   ", c["refusal"].split(" The questions it answers today:")[0][:520])
