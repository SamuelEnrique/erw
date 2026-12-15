"""Chain 910, part C: what the engine's pick does with each of the thirty questions, before any table is read.

    .venv\\Scripts\\python.exe runs\\c910\\thirty_pick.py [path to the research folder] > docs\\state\\c910\\thirty_pick.txt

No table is opened and no model is called (RESEARCH_GENERAL=off). For each question: the written answer that takes
it, or why none does (held grid, not held, place, measure, period, none).
"""
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
R = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "erw-c910-research", "warehouse", "analysis", "research")
R = os.path.abspath(R)
sys.path.insert(0, R)
import engine  # noqa: E402

with open(os.path.join(R, "thirty_c910.json"), encoding="utf-8") as f:
    qs = json.load(f)["questions"]
print("engine:", R, "| modules:", len(engine.MODULES))
tally = {}
for q in qs:
    m, why = engine.pick(q["question"])
    kind = "taken by " + m.NAME if m else "not taken: " + why[0]
    tally[kind.split(":")[0].split(" by ")[0]] = tally.get(kind.split(":")[0].split(" by ")[0], 0) + 1
    print(f"{q['id']} [{q['persona']}; expect {q['expect']}] {kind}")
    print("     ", q["question"])
    if not m:
        print("      why:", json.dumps(why[1], ensure_ascii=False)[:300])
print(tally)
