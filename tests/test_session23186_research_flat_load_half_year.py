"""Chain 910 (session 23186): a flat load over the first or second half of a year, and Houston as a place the flat-load answer reads (the
sixteenth thirty's rb04, "Running around the clock at ERCOT's Houston hub over the first half of 2025, what did a 60 MW load pay at real-time
prices, and how many tons of CO2 came with it?", refused for naming Houston).

On session 23147's MADE-UP tables (its writer is imported), 2019 on the UTC clock: the North hub day-ahead 20 in every hour and real-time a
mean of 21, ERCO 400 kg per MWh in every hour. The first half of 2019 holds 181 days, 4,344 hours: a flat 60 MW load pays USD 5,212,800
day-ahead and USD 5,473,440 real-time, with 104,256 t of CO2. Houston's hub is not written, so a Houston question reaches the answer and is
refused for the hours it lacks, not for the word. No warehouse table, no network, no model.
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
from test_session23147_research_flat_load_ercot_rt import YEAR, tables  # noqa: E402


class HalfYear(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_rb04_wording_at_the_north_hub(self):
        card = self.ask(f"Running around the clock at ERCOT's North hub over the first half of {YEAR}, what did a 60 MW load pay at real-time "
                        "prices, and how many tons of CO2 came with it?")
        self.assertEqual(card.get("id"), "flat_load_dollars_tons", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["hours"], n["hours_period"], n["ercot_usd"], n["ercot_usd_rt"], n["ercot_t"]), (4344, 4344, 5212800.0, 5473440.0, 104256.0))
        self.assertTrue(card["subtitle"].startswith(f"A flat 60 MW load in the first half of {YEAR}, at day-ahead prices"), card["subtitle"])

    def test_the_second_half(self):
        n = self.ask(f"What did a flat 60 MW load at ERCOT's North hub pay for day-ahead energy in the second half of {YEAR}, and how many tons "
                     "of CO2 did it carry?")["numbers"]
        self.assertEqual((n["hours"], n["ercot_usd"]), (4416, 20.0 * 60 * 4416))

    def test_houston_reaches_the_answer(self):
        card = self.ask(f"Running around the clock at ERCOT's Houston hub over the first half of {YEAR}, what did a 60 MW load pay at real-time "
                        "prices, and how many tons of CO2 came with it?")
        self.assertNotIn("names houston", card.get("refusal") or "")
        self.assertIn("ERCOT 0 of 4,344 hours", card.get("refusal") or "")      # the hub holds no price on these tables

    def test_what_stays_refused(self):
        self.assertIn("(quarter)", self.ask(f"What did a flat 60 MW load in ERCOT pay for energy in the first quarter of {YEAR}, and how many tons "
                                            "of CO2 did it carry?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
