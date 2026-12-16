"""Chain 910 (session 23206): a question asking what someone will do, or who gives the best terms, is refused by name (the seventeenth
thirty's sb05, "What will the Fed do with rates at its next meeting?", and sf05, "Which Virginia county will approve the next big data
center campus?", refused with no reason and sent to the planner; sa05, "Which battery integrator gives the best warranty terms for a 10 MW
site?", refused for its "10 MW"). engine.pick alone: no table, no network and no model.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

FORECAST = "the ERW answers from what was published, not forecasts"
ADVICE = "the ERW gives figures, not advice, and does not say which option is better; it can give the figures of each"


class Named(unittest.TestCase):
    def test_sb05_and_sf05_are_forecasts(self):
        for q in ("What will the Fed do with rates at its next meeting?", "Which Virginia county will approve the next big data center campus?",
                  "Who will win the next capacity auction?"):
            self.assertEqual(engine.pick(q), (None, ("none", [FORECAST])), q)

    def test_sa05_is_advice(self):
        self.assertEqual(engine.pick("Which battery integrator gives the best warranty terms for a 10 MW site?"), (None, ("none", [ADVICE])))

    def test_another_reason_is_kept_and_a_held_grid_first(self):
        for q in ("Where will ERCOT North's August 2026 on-peak forward settle?", "Which Texas county will approve a 400 MW campus's permits fastest?"):
            self.assertEqual(engine.pick(q), engine._pick_206(q), q)      # refused before, its reasons as they were
        self.assertEqual(engine.pick("What will MISO's price be next week?")[1][0], "held")

    def test_a_question_an_answer_takes_is_not_touched(self):
        self.assertFalse(engine.FORECAST_206.search("How much would a flat 10 MW load have paid at NP15 in 2019?"))
        q = "What was the average day-ahead price at SP15 in 2019?"
        self.assertIsNotNone(engine.pick(q)[0])
        self.assertEqual(engine.pick(q), engine._pick_206(q))

if __name__ == "__main__":
    unittest.main()
