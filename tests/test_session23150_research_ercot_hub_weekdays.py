"""Chain 910 (session 23150): an ERCOT hub's prices on weekdays or weekends, and on-peak as the question defines it (the fourteenth thirty's
pe01, "What was ERCOT North's average day-ahead on-peak price, weekdays from 7 a.m. to 10 p.m. Central, in the fourth quarter of 2025?",
refused for asking on-peak).

On session 23111's MADE-UP table (ERCOT's West hub, July 2019, Central daylight time: day-ahead 20 but 300 at 18:00 of 3, 10 and 17 July,
three Wednesdays; real-time 20 but 500 at 12:00 of 5 July, a Friday, and -5 at 04:00 of 10 July). July 2019 has 23 weekdays and 8 weekend
days. From 6 p.m. to 7 p.m. on weekdays the day-ahead mean is (3 x 300 + 20 x 20) / 23; on weekends every price is 20. No warehouse table, no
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
from test_session23111_research_hub_days_past import write  # noqa: E402


class Weekdays(unittest.TestCase):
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

    def test_pe01_wording(self):
        card = self.ask("What was ERCOT West's average day-ahead on-peak price, weekdays from 6 p.m. to 7 p.m. Central, in July 2019?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["dam_hours"], n["rtm_intervals"]), (23, 92))
        self.assertAlmostEqual(n["dam_mean_usd"], (3 * 300 + 20 * 20) / 23)
        self.assertTrue(card["subtitle"].startswith("The on-peak day-ahead price at ERCOT's West hub averaged USD 56.52 per MWh from 6 p.m. to 7 p.m. "
                                                    "on weekdays (Monday to Friday), Central prevailing time, over July 2019"), card["subtitle"])
        self.assertIn("23 days of July 2019; a holiday that falls on a weekday is a weekday here", card["why"])
        self.assertIn("On-peak is read as the question defines it", card["why"])

    def test_weekends_whole_days(self):
        card = self.ask("What was the average day-ahead price at ERCOT's West hub on weekends in July 2019?")
        n = card["numbers"]
        self.assertEqual((n["dam_hours"], n["rtm_intervals"], n["dam_mean_usd"], n["rtm_mean_usd"]), (192, 768, 20.0, 20.0))
        self.assertIn("on weekends (Saturday and Sunday) over July 2019", card["subtitle"])

    def test_on_peak_undefined_and_off_peak_are_refused(self):
        # on-peak alone stays the engine's refusal (test 15806); with its days and no clock hours, this answer's
        self.assertIn("condition the answer does not apply (on-peak)",
                      self.ask("What was ERCOT West's average on-peak day-ahead price in July 2019?").get("refusal") or "")
        self.assertIn("does not name both its days and its clock hours",
                      self.ask("What was ERCOT West's average on-peak day-ahead price on weekdays in July 2019?").get("refusal") or "")
        self.assertIn("off-peak", self.ask("What was ERCOT West's average off-peak day-ahead price in July 2019?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
