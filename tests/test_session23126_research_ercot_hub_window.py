"""Chain 910 (session 23126): an ERCOT hub's prices inside a daily window of clock hours (the thirteenth thirty's of04, "Across July and
August 2025, what was the average day-ahead price at ERCOT's West hub between 2 p.m. and 7 p.m. Central?", given no answer: clock words were
in AVOID).

On session 23111's MADE-UP table (ERCOT's West hub, July 2019, Central daylight time: day-ahead 20 but 300 from 18:00 of 3, 10 and 17 July;
real-time 20 but 500 at 12:00 of 5 July and -5 at 04:00 of 10 July). From 6 p.m. to 7 p.m. the day-ahead mean is (3 x 300 + 28 x 20) / 31;
from noon to 1 p.m. the real-time mean is (500 + 123 x 20) / 124. No warehouse table, no network and no model.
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


class TheWindow(unittest.TestCase):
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

    def test_of04_wording(self):
        card = self.ask("In July 2019, what was the average day-ahead price at ERCOT's West hub between 6 p.m. and 7 p.m. Central?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["dam_hours"], n["rtm_intervals"]), (31, 124))
        self.assertAlmostEqual(n["dam_mean_usd"], (3 * 300 + 28 * 20) / 31)
        self.assertTrue(card["subtitle"].startswith("The day-ahead price at ERCOT's West hub averaged USD 47.10 per MWh from 6 p.m. to 7 p.m. each "
                                                    "day, Central prevailing time, over July 2019"), card["subtitle"])

    def test_noon_and_a_real_time_mean(self):
        n = self.ask("What was the mean real-time price at ERCOT's West hub from noon to 1 p.m. each day in July 2019?")["numbers"]
        self.assertAlmostEqual(n["rtm_mean_usd"], (500 + 123 * 20) / 124)

    def test_one_clock_hour_is_refused_by_name(self):
        card = self.ask("What was the day-ahead price at ERCOT's West hub at 5 p.m. in July 2019?")
        self.assertIn("names one clock hour", card.get("refusal") or "")

    def test_no_window_is_as_before(self):
        n = self.ask("What was the mean day-ahead price at ERCOT's West hub in July 2019?")["numbers"]
        self.assertEqual(n["dam_hours"], 744)


if __name__ == "__main__":
    unittest.main()
