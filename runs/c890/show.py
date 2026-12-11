"""Chain 890: print each record of a run file in short: id, status, cost, answer, citations, and each tool call's tool and
table. For reading only; nothing is written.

    .venv/Scripts/python.exe runs/c890/show.py runs/c890/run_l.json [ids]
"""
import json
import sys

run = json.load(open(sys.argv[1], encoding="utf-8"))
only = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
for q in run["questions"]:
    if only and q["id"] not in only:
        continue
    calls = []
    for t in q.get("trace") or []:
        inp = t.get("input") or {}
        out = t.get("out") or {}
        calls.append(f"{t.get('tool')}({inp.get('table') or inp.get('query') or ''}{' ' + str(inp.get('entity')) if inp.get('entity') else ''})"
                     + (" HELD" if out.get("held") else "") + (" ERR" if t.get("is_error") or t.get("isError") else ""))
    cites = [c.get("table") for c in (q.get("citations") or [])]
    print(f"== {q['id']} {q['status']} USD {q.get('cost_usd', 0):.4f} retried={q.get('retried')}")
    print("   calls:", "; ".join(calls))
    print("   cites:", cites)
    print("   answer:", (q.get("answer") or "").replace("\n", " / "))
