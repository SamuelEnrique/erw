"""Chain 910: one question asked through the engine (no model), its card and files kept in the folder given.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\card_to_folder.py <out folder> "<question>"
"""
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

out, question = sys.argv[1], sys.argv[2]
if not out.strip():
    raise SystemExit("an empty out folder: nothing asked")
c = engine.answer(question, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
print(c["id"], "| reproduced", (c.get("reproduced") or {}).get("python_all_matched"))
print(c.get("subtitle") or c.get("refusal"))
print("files:", sorted(os.listdir(out)) if os.path.isdir(out) else "none")
