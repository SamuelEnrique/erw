"""Chain 910 (session 23190): the sixteenth thirty's three refusals. rb05, "Where will the 10-year Treasury yield end 2026?", was refused as
"2026 is not over" by the Treasury answer; re05, "Which way will the West hub's basis to ERCOT North move this winter?", and rd05, "Which
climate tech accelerators turn out the most successful grid startups?", were sent to the planner. The first two are forecasts ("will ...
end", "will ... move"), the third a judgment of what no table holds. Each is refused by the engine before any answer reads it; the same
questions asked of the past still reach their answers. No table, no network, no model: only the engine's pick is read.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

FORECAST = "the ERW answers from what was published, not forecasts"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return engine.pick(question)


class Refusals(unittest.TestCase):
    def test_rb05_and_re05_are_forecasts(self):
        for q in ("Where will the 10-year Treasury yield end 2026?", "Which way will the West hub's basis to ERCOT North move this winter?",
                  "Where will Henry Hub gas settle next month?", "Will the North hub's day-ahead price climb this summer?"):
            m, why = pick(q)
            self.assertIsNone(m, q)
            self.assertEqual(why[0], "none", q)
            self.assertIn(FORECAST, why[1], q)

    def test_rd05_accelerators_are_not_held(self):
        m, why = pick("Which climate tech accelerators turn out the most successful grid startups?")
        self.assertIsNone(m)
        self.assertTrue(any("startup accelerators or incubators" in x for x in why[1]), why)

    def test_the_past_still_reaches_its_answer(self):
        self.assertEqual(getattr(pick("Where did the 10-year Treasury yield end 2025?")[0], "NAME", None), "treasury_yield_year")
        self.assertEqual(getattr(pick("How often was the real-time price at ERCOT's West hub below zero in 2025?")[0], "NAME", None), "ercot_hub_price")


if __name__ == "__main__":
    unittest.main()
