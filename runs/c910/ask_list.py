"""Chain 910: a list of questions asked through the Research engine with its checks on, no model (RESEARCH_GENERAL=off).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\ask_list.py <questions.json> <out folder> [key ...]

questions.json: [{"key": "w1", "question": "..."}, ...]. Each card and its files go to <out folder>\\<key>. Tables are
read from the main copy's linked folder (runs\\c910\\in). Prints the pick, the sentence, the numbers and the checks.
"""
import json
import os
import sys
import time

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
if len(sys.argv) < 3 or not sys.argv[2].strip():
    sys.exit("give the questions file and a full output folder")
with open(sys.argv[1], encoding="utf-8") as f:
    qs = json.load(f)
qs = qs.get("questions", qs) if isinstance(qs, dict) else qs
OUT = os.path.abspath(sys.argv[2])
only = set(sys.argv[3:])
for q in qs:
    key = q.get("key") or q.get("id")
    if only and key not in only:
        continue
    t0 = time.time()
    lines = []
    c = engine.answer(q["question"], in_dir=IN, out_dir=os.path.join(OUT, key), checks=True, log=lines.append)
    print("=" * 100)
    print(key, "|", q["question"])
    print("log:", " || ".join(lines))
    if c["id"] == "research_refusal":
        print("REFUSED:", c["refusal"].split(" The questions it answers today:")[0])
    else:
        print("id:", c["id"], "| answers:", c.get("answers"))
        print("sentence:", c.get("subtitle"))
        print("why:", c.get("why"))
        print("numbers:", json.dumps(c.get("numbers")))
        rp = c.get("reproduced") or {}
        print("python all matched:", rp.get("python_all_matched"), "|", len(rp.get("python") or []), "numbers | stata:", rp.get("stata"))
        for x in c.get("table_lines") or []:
            print("table:", json.dumps(x))
    print("seconds:", round(time.time() - t0, 1))
