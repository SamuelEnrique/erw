"""Chain 910 (session 23204): a CAISO hub that "clears negative" names its day-ahead price (the seventeenth thirty's se02, "For how many hours
of 2024 did ZP26 clear negative in the day-ahead market?", taken by no answer: no word of the answer's price group).

On session 23039's MADE-UP table (every price invented): SP15 in 2018 is 20 outside the summer and 50 in June, July and August, but -5 at
12:00 every summer day and 0 at 13:00 on 1 June, so 30 + 31 + 31 = 92 hours are below zero and 93 at zero or below. No warehouse table, no
network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23039_research_hub_summer import write  # noqa: E402


class ClearsNegative(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_se02_wording(self):
        for q in ("For how many hours of 2018 did SP15 clear negative in the day-ahead market?",
                  "How many hours in 2018 did SP15 settle below zero day-ahead?"):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "hub_price_year", card.get("refusal"))
            self.assertTrue(card["reproduced"]["python_all_matched"])
            self.assertEqual((card["numbers"]["negative_hours"], card["numbers"]["zero_or_below_hours"]), (92, 93), q)
            self.assertTrue(card["subtitle"].startswith("In 2018, the day-ahead price at CAISO's SP15 hub was below zero in 92 of all 8,760 hours"),
                            card["subtitle"])

    def test_real_time_still_does_not_come_here(self):
        m, _ = engine.pick("For how many hours of 2018 did SP15 clear negative in real time?")
        self.assertNotEqual(getattr(m, "NAME", None), "hub_price_year")


if __name__ == "__main__":
    unittest.main()
