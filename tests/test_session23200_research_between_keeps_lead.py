"""Chain 910 (session 23200): a period said before "the gap between" two sides is kept (found while mending the seventeenth thirty's se01:
"From March to May 2025, what was the spread between ERCOT's Houston and West hub real-time prices on average?" was set side by side with the
words before "between" dropped, and each side read the latest month held).

The sides' questions are checked on their own, and a card on session 23084's MADE-UP table (2018 in Central time: Houston day-ahead 40,
real-time 38; West 30 and 31; North 25 and 24, every hour): asked "In 2018, ...", each side reads 2018. No warehouse table, no network, no model.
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
import q_ercot_hub_price as hub  # noqa: E402
from test_session23084_research_gap_between_sides import write  # noqa: E402


class TheLead(unittest.TestCase):
    def test_the_words_before_lead_each_side(self):
        got = engine.sides_named("From March to May 2025, what was the spread between ERCOT's Houston and West hub real-time prices on average?", hub)
        self.assertEqual(got, [("Houston", "From March to May 2025, what was the ERCOT's Houston hub real-time prices on average?"),
                               ("West", "From March to May 2025, what was the ERCOT's West hub real-time prices on average?")])

    def test_no_lead_reads_as_before(self):
        got = engine.sides_named("How wide was the gap between the average day-ahead prices at ERCOT's Houston and West hubs in 2025?", hub)
        self.assertEqual(got[0], ("Houston", "What was the average day-ahead prices at ERCOT's Houston hubs in 2025?"))

    def test_a_period_after_the_question_word_is_not_carried(self):
        self.assertIsNone(engine.sides_named("What was, over 2025, the spread between ERCOT's Houston and West hub day-ahead prices?", hub))


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_each_side_reads_the_year_said_first(self):
        with tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            card = engine.answer("In 2018, what was the difference between the average day-ahead prices at ERCOT's North and West hubs?",
                                 in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card.get("sides"), ["North", "West"], card.get("refusal"))
        self.assertIn("The day-ahead price at ERCOT's North hub averaged USD 25.00 per MWh over 2018", card["subtitle"])
        self.assertIn("The day-ahead price at ERCOT's West hub averaged USD 30.00 per MWh over 2018", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
