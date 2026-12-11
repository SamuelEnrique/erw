"""Chain 890 (session 17813): row RT1 on the Python twin (warehouse/chat/ask.py refusal_figures), run while the change of
runs/c890/rt1_py.diff stands in the worktree, before it is taken out again. For every refusal recorded in this chain's run
files: what the twin now finds. And the site test's line-99 case. No model, no request; no value but the made-up 61.20.

    .venv/Scripts/python.exe runs/c890/check_rt1_py.py > runs/c890/check_rt1_py.out 2>&1; echo "exit=$?"
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "warehouse", "chat"))
import ask  # noqa: E402

found = []
refusals = 0
for f in ["run_l.json", "run_h.json", "run_l2.json", "run_m.json", "run_m5b.json", "run_g.json", "run_e.json"]:
    run = json.load(open(os.path.join(HERE, f), encoding="utf-8"))
    for q in run["questions"]:
        if q.get("status") != "not_in_warehouse" or not q.get("answer"):
            continue
        refusals += 1
        figs = ask.refusal_figures(q["answer"], q["question"])
        if figs:
            found.append({"id": q["id"], "figures": figs})
plant = ask.refusal_figures("Not in the warehouse: no plant of 1,227 MW is listed.", "Is there a 1,227 MW plant in the queue?")
print(json.dumps({"refusals": refusals, "with_a_figure": found, "line_99_case": plant}))
