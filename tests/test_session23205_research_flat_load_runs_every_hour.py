"""Chain 910 (session 23205): a load "running every hour" is a flat load (the seventeenth thirty's sb04, "What would a 40 MW load running every
hour have paid for day-ahead energy at NP15 in 2025, with its tons of CO2 at CAISO's average rate?", taken by no answer: no flat word).

On session 23013's MADE-UP tables (2019: NP15 40 every hour; CAISO's rate 200 kg per MWh from its hundredth hour): a 10 MW load at NP15 over
the 8,660 hours with both pays 40 x 10 x 8,660 and carries 200 x 10 x 8,660 / 1,000 t. A load running only from 9 a.m. to 5 p.m. is still
not flat. No warehouse table, no network and no model.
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
from test_session23013_research_flat_load_dollars_tons import tables  # noqa: E402


class RunsEveryHour(unittest.TestCase):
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

    def test_sb04_wording(self):
        for q in ("What would a 10 MW load running every hour have paid for day-ahead energy at NP15 in 2019, with its tons of CO2 at CAISO's "
                  "average rate?",
                  "A 10 MW load operating all hours at NP15 in 2019: what did it pay for day-ahead energy, and its tons of CO2?"):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "flat_load_dollars_tons", card.get("refusal"))
            self.assertTrue(card["reproduced"]["python_all_matched"])
            n = card["numbers"]
            self.assertEqual(n["hours"], 8660, q)
            self.assertAlmostEqual(n["caiso_usd"], 40 * 10 * 8660)
            self.assertAlmostEqual(n["caiso_t"], 200 * 10 * 8660 / 1000)
            self.assertTrue(card["subtitle"].startswith("A flat 10 MW load in 2019, at day-ahead prices: CAISO at its NP15 hub"), card["subtitle"])

    def test_a_load_running_part_of_the_day_is_not_flat(self):
        card = self.ask("What would a 10 MW load running only from 9 a.m. to 5 p.m. have paid for day-ahead energy at NP15 in 2019?")
        self.assertNotIn("A flat 10 MW load", card.get("subtitle") or "")


if __name__ == "__main__":
    unittest.main()
