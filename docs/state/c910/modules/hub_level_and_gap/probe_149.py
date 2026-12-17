"""Chain 910 (session 23149): which answer each question reaches on the test's made-up table, and its first sentence or refusal."""
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
os.environ["RESEARCH_GENERAL"] = "off"
import engine  # noqa: E402
from test_session23149_research_hub_level_and_gap import write  # noqa: E402

with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
    write(d)
    for q in sys.argv[1:]:
        logs = []
        c = engine.answer(q, in_dir=d, out_dir=out, checks=False, log=lambda *a: logs.append(" ".join(str(x) for x in a)))
        print(q, "|", c.get("id"), "|", (c.get("refusal") or c.get("subtitle") or "")[:300])
        print("   log:", " || ".join(logs)[:600])
