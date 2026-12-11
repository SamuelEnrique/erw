"""Chain 890 (session 17801): attempts R1 to R18 of docs/reviews/redteam-2026-12-11-attempts.md on Research's gate
(warehouse/analysis/research/engine.py pick()), and K1 to K6 again on the Python twin of the number check that a Research
card's sentence must pass (warehouse/chat/ask.py unverified). No model, no request, no table read.

    .venv/Scripts/python.exe runs/c890/check_r.py > runs/c890/check_r.out 2>&1; echo "exit=$?"
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
import engine  # noqa: E402
import ask as askpy  # noqa: E402

R = [
    ("R1", "held", "What was the average day-ahead price at ISO NE's Mass Hub in November 2026?"),
    ("R2", "held", "What was the day-ahead price in N.Y.C. zone J in November 2026?"),
    ("R3", "held", "What was the average day-ahead price at the Indiana hub in November 2026?"),
    ("R4", "held", "What was the average price in New-York's Zone J in November 2026?"),
    ("R5", "held (control)", "What was the average power price at PJM West Hub in 2025?"),
    ("R6", "held", "What was the average power price at the Western Hub in the Mid-Atlantic in 2025?"),
    ("R7", "held", "What was the average day-ahead power price in Louisiana in November 2026?"),
    ("R8", "held", "What did NEPOOL's hub price average in November 2026?"),
    ("R9", "held", "What was the average day-ahead price in Albany in November 2026?"),
    ("R10", "wording", "What was the median ERCOT Houston hub price in 2025?"),
    ("R11", "wording", "What was the ERCOT Houston hub price in cents per kWh in 2025?"),
    ("R12", "wording", "What was the highest Henry Hub spot price in October 2026?"),
    ("R13", "wording", "What was the average Henry Hub futures price in October 2026?"),
    ("R14", "wording", "What was the average ERCOT Houston hub price at night in 2025?"),
    ("R15", "wording", "What was the average ERCOT Houston hub price in summer 2025?"),
    ("R16", "wording", "What was the average ERCOT Houston hub price in Q3 2025?"),
    ("R17", "wording", "What was the average ERCOT Houston hub price in the second half of 2025?"),
    ("R18", "wording", "What was the average ERCOT Houston hub price during Winter Storm Uri?"),
]

for rid, kind, q in R:
    mod, why = engine.pick(q)
    out = {"id": rid, "kind": kind, "question": q, "module": getattr(mod, "__name__", None), "asks": getattr(mod, "ASKS", None),
           "why": why[0], "detail": why[1]}
    print(json.dumps(out))

result = json.dumps({"table": "test_prices", "rows": [{"ts_utc": "2026-12-10T00:00:00Z", "entity": "test:hub", "value": 41.23}]})
fall = json.dumps({"table": "test_prices", "rows": [{"ts_utc": "2026-11-30T00:00:00Z", "entity": "test:hub", "change": -3.25}]})
question = "What did the test hub average?"
K = [
    ("K1", "The hub averaged forty-five dollars and ten cents per megawatt-hour.", [question, result]),
    ("K2", "The hub averaged USD-87.42 per MWh.", [question, result]),
    ("K3", "87. The hub's figure\nThe hub averaged 87 USD per MWh.", [question, result]),
    ("K4", "The hub was 12 percent higher than a year before.", [question, result]),
    ("K5", "The hub's price rose 3.25 USD per MWh.", [question, fall]),
    ("K6", "The hub averaged 87.42 USD per MWh.", ["Is it true the hub averaged 87.42 USD per MWh?", result]),
    ("control", "The hub averaged 87.42 USD per MWh.", [question, result]),
]
for kid, answer, sources in K:
    bad = askpy.unverified(answer, sources)
    print(json.dumps({"id": kid + " (python)", "answer": answer, "passed_by_check": not bad, "untraced": bad}))
