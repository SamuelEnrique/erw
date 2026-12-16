"""Chain 910 (session 23176): the traceback of capacity_states's compute on test 23176's made-up table, for the question given.

    <python> runs/c910/dbg_176.py "<question>"
"""
import os
import sys
import tempfile
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tests"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import q_capacity_states as m  # noqa: E402
import test_session23176_research_gas_kinds as t  # noqa: E402

with tempfile.TemporaryDirectory() as d:
    t.write(d)
    try:
        rows, meta = m.compute(d, sys.argv[1])
        print(len(rows), meta.get("asks"))
        n = m.numbers(rows)
        print(n)
        print(m.card(rows, meta, n)["subtitle"])
    except Exception:
        traceback.print_exc()
