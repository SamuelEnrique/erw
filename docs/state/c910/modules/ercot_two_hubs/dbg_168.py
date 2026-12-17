"""Chain 910 (session 23168): run q_ercot_hub_price.compute and numbers on one question, printing any error whole."""
import os
import sys
import traceback

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "warehouse", "analysis", "research"))
import q_ercot_hub_price as q  # noqa: E402

try:
    rows, meta = q.compute(sys.argv[1], sys.argv[2])
    n = q.numbers(rows)
    print(n)
    print(q.card(rows, meta, n)["subtitle"])
except Exception:
    traceback.print_exc()
