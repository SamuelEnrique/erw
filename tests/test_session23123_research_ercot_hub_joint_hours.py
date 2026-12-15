"""Chain 910 (session 23123): ERCOT hub hours with the real-time price below zero while the same hour's day-ahead price was above a level
(the thirteenth thirty's oa02, "In 2025, how many hours at ERCOT's South hub had a real-time price below zero while the day-ahead price for
that hour was above $20/MWh?", given the year's hours below zero with the day-ahead condition left out).

On session 23111's MADE-UP table (ERCOT's West hub, July 2019: day-ahead 20 in every hour but 300 from 18:00 of 3, 10 and 17 July; real-time
20 but 500 at 12:00 of 5 July and -5 at 04:00 of 10 July): above USD 10 day-ahead, 744 hours, one holding an interval below zero, none whose
mean was; above USD 50, 3 hours, none. No warehouse table, no network and no model.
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
from test_session23111_research_hub_days_past import write  # noqa: E402


class Joined(unittest.TestCase):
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

    def test_oa02_wording(self):
        card = self.ask("In July 2019, how many hours at ERCOT's West hub had a real-time price below zero while the day-ahead price for that "
                        "hour was above $10/MWh?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["joint_dam_hours_above"], n["joint_hours_any_negative"], n["joint_hours_mean_negative"]), (744, 1, 0))
        self.assertTrue(card["subtitle"].startswith("In July 2019, at ERCOT's West hub, the real-time price averaged below zero in 0 clock hours whose "
                                                    "day-ahead price was above USD 10.00 per MWh, and fell below zero in at least one 15-minute "
                                                    "interval in 1, of the 744 hours priced above USD 10.00 day-ahead. "), card["subtitle"])

    def test_the_day_ahead_named_first(self):
        n = self.ask("How many hours of July 2019 at ERCOT's West hub had a day-ahead price above $50 per MWh while real-time went "
                     "negative?")["numbers"]
        self.assertEqual((n["joint_dam_hours_above"], n["joint_hours_any_negative"], n["joint_hours_mean_negative"]), (3, 0, 0))

    def test_no_join_is_as_before(self):
        n = self.ask("How many hours of July 2019 was the real-time price at ERCOT's West hub below zero?")["numbers"]
        self.assertNotIn("joint_hours_any_negative", n)
        self.assertEqual(n["rtm_hours_any_negative"], 1)


if __name__ == "__main__":
    unittest.main()
