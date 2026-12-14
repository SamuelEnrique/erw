"""Chain 910: every earlier test question that a results file records as answered, asked again through today's engine on
this machine's tables: is it still answered, and by the same written answer?

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\answers_regress.py > docs\\state\\c910\\answers_regress.txt

No model (RESEARCH_GENERAL=off). The files read: the twenties of chain 840 (twenty_c840*_results.json) and this chain's
thirty, twenty and ten. A number can differ from the recorded one because the tables are newer; what is compared is the
outcome and the answer that took the question. A question recorded as answered by the planner (a general answer) is
not asked: the planner is off.
"""
import glob
import json
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
R = os.path.join(WT, "warehouse", "analysis", "research")
sys.path.insert(0, R)
import engine  # noqa: E402

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
names = {__import__(m).NAME for m in engine.MODULES}
same = moved = lost = skipped = 0
for p in sorted(glob.glob(os.path.join(R, "*_results*.json"))):
    with open(p, encoding="utf-8") as f:
        rows = json.load(f).get("rows", [])
    for r in rows:
        if r.get("outcome") != "answered":
            continue
        if r.get("answer") not in names:
            skipped += 1
            continue
        with tempfile.TemporaryDirectory() as out:
            c = engine.answer(r["question"], in_dir=IN, out_dir=out, checks=True, log=lambda *a: None)
        ok = (c.get("reproduced") or {}).get("python_all_matched")
        if c["id"] == r["answer"] and ok:
            same += 1
        elif c["id"] == "research_refusal":
            lost += 1
            print(f"NOW REFUSED {os.path.basename(p)} {r['id']} (was {r['answer']}): {r['question']}")
            print("     ", c["refusal"].split(" The questions it answers today:")[0][:300])
        else:
            moved += 1
            print(f"MOVED {os.path.basename(p)} {r['id']}: {r['answer']} -> {c['id']} (reproduced {ok}): {r['question']}")
print(f"still answered by the same answer and reproduced: {same} | now refused: {lost} | moved or not reproduced: {moved} | recorded as the planner's, not asked: {skipped}")
