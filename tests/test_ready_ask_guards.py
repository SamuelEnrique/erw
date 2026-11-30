"""The chat audit of 26 November 2026, finding 2, its counting half (session 11406's wip/ready-ask-guards; decided by
chain 795 on 29 November 2026): warehouse/chat/eval/eval_loop.py recorded an errored question at USD 0, so ten questions
that each spend USD 0.25 and then fail ran past a cap of USD 1.00. An errored question is now counted at what its client
spent before the error. The other half (a cap refused while the ledger is off) is not here: the evaluation is started
with ERW_LEDGER=0, so it would refuse every call. Stubs only, no model call."""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
for p in ("warehouse", os.path.join("warehouse", "chat"), os.path.join("warehouse", "chat", "eval")):
    if os.path.join(ROOT, p) not in sys.path:
        sys.path.insert(0, os.path.join(ROOT, p))


class AnErroredQuestionIsCounted(unittest.TestCase):
    def test_the_code(self):
        with open(os.path.join(ROOT, "warehouse", "chat", "eval", "eval_loop.py"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn("rec, error, asker = {}, None, None", s)
        self.assertIn("cost = float(asker.client.spent())", s)

    def test_ten_failing_questions_stop_at_the_cap(self):
        try:
            import eval_loop
        except Exception as exc:
            self.skipTest(f"eval_loop does not import here: {exc}")

        class Client:
            def __init__(self):
                self.n = 0

            def spent(self):
                return 0.25 * self.n

        class Asker:
            def __init__(self, grid=None, record_tools=True):
                self.client = Client()

            def ask(self, q):
                self.client.n = 1
                raise RuntimeError("the stand-in fails after spending USD 0.25")

        ask = type("ask", (), {"Asker": Asker})
        E = type("E", (), {"GRID_SLUG": {}})
        qs = [{"id": f"q{i}", "grid": "", "via": "warehouse", "question": "?"} for i in range(10)]
        import tempfile
        with tempfile.TemporaryDirectory() as d, mock.patch.object(eval_loop, "backend_words", lambda: "stand-in"):
            run = eval_loop.ask_all(E, ask, qs, os.path.join(d, "run.json"), 1.00, None, "11406", "test")
        spent = sum(x["cost_usd"] for x in run["questions"])
        print(f"asked {len(run['questions'])} of 10, spent USD {spent:.2f} under a cap of USD 1.00 (main: 10 asked, recorded USD 0)")
        self.assertLess(len(run["questions"]), 10)
        self.assertTrue(all(x["cost_usd"] == 0.25 for x in run["questions"]))


if __name__ == "__main__":
    unittest.main()
