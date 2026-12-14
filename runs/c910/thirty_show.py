"""Chain 910: the thirty's results file, one block a question (the outcome, the answer that took it, its sentence or refusal).

    .venv\\Scripts\\python.exe runs\\c910\\thirty_show.py [results.json] > docs\\state\\c910\\thirty_results.txt
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "erw-c910-research", "warehouse", "analysis", "research", "thirty_c910_results.json")
with open(P, encoding="utf-8") as f:
    j = json.load(f)
print("asked on", j["asked_on"], "|", json.dumps(j["summary"]))
for r in j["rows"]:
    print()
    print(f"{r['id']} [{r['subject']}; expect {r['expect']}] {r['outcome'].upper()}" + (f" by {r['answer']}" if r.get("answer") else "")
          + (f" | reproduced {r.get('reproduced')}" if r["outcome"] == "answered" else "") + f" | {r['seconds']} s")
    print("  Q:", r["question"])
    print("  A:", (r.get("sentence") or "")[:700])
