"""Chain 910 (session 23122): a CAISO hub's real-time price inside a daily window of clock hours (the thirteenth thirty's oe01, "What was the
average real-time price at SP15 from 6 p.m. to 9 p.m. Pacific across July 2025?", given the whole month).

On session 23113's MADE-UP table (NP15, March to May 2019, standard time: real-time 20, but -10 in the first two quarter hours of 11:00 and
-30 in all of 12:00; day-ahead 25, but -5 at 12:00): from 11 a.m. to 1 p.m. in April 2019 holds 30 x 8 quarter hours, 6 a day below zero, a
mean of (2 x 20 - 2 x 10 - 4 x 30) / 8 = -12.5, and day-ahead 60 hours, 30 below zero, a mean of 10. No warehouse table, no network and no
model.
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
from test_session23113_research_caiso_hub_rt import write  # noqa: E402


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

    def test_oe01_wording(self):
        card = self.ask("What was the average real-time price at NP15 from 11 a.m. to 1 p.m. Pacific across April 2019?")
        self.assertEqual(card.get("id"), "caiso_hub_rt", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["rtm_intervals"], n["rtm_negative_intervals"], n["dam_hours"], n["dam_hours_negative"]), (240, 180, 60, 30))
        self.assertAlmostEqual(n["rtm_mean_usd"], -12.5)
        self.assertAlmostEqual(n["dam_mean_usd"], 10.0)
        self.assertTrue(card["subtitle"].startswith("Over April 2019, from 11 a.m. to 1 p.m. each day on Pacific standard time (UTC-8 all year), the "
                                                    "real-time price at CAISO's NP15 hub averaged USD -12.50 per MWh, against USD 10.00 day-ahead"),
                        card["subtitle"])

    def test_a_window_with_no_price_below_zero(self):
        n = self.ask("How often was NP15's real-time price below zero between 1 p.m. and 3 p.m. over March to May 2019?")["numbers"]
        self.assertEqual((n["rtm_intervals"], n["rtm_negative_intervals"]), (92 * 8, 0))

    def test_one_clock_hour_is_refused_by_name(self):
        self.assertIn("names one clock hour", self.ask("What was NP15's real-time price at 6 p.m. in April 2019?").get("refusal") or "")

    def test_no_window_is_as_before(self):
        n = self.ask("Over March to May 2019, how often was NP15's real-time price below zero in CAISO?")["numbers"]
        self.assertEqual(n["rtm_intervals"], 8832)


if __name__ == "__main__":
    unittest.main()
