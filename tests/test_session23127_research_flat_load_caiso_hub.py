"""Chain 910 (session 23127): a flat load at one CAISO hub named (the thirteenth thirty's of01, "A 50 MW campus at SP15 drawing the same
power every hour of 2024: what was its day-ahead energy bill, and its tons of CO2 at CAISO's average rate?", given no answer: "campus" was
not a load word and SP15 did not name CAISO).

On session 23013's MADE-UP tables (2019: SP15 30 and NP15 40 every hour; CAISO's rate 200 kg per MWh from its hundredth hour): a 10 MW load
at SP15 over the 8,660 hours with both pays 30 x 10 x 8,660 and carries 200 x 10 x 8,660 / 1,000 t; at NP15, 40 a MWh; CAISO named alone
is the plain mean, 35. No warehouse table, no network and no model.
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
import q_flat_load_dollars_tons as q  # noqa: E402
from test_session23013_research_flat_load_dollars_tons import tables  # noqa: E402


class OneHub(unittest.TestCase):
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

    def test_of01_wording(self):
        card = self.ask("A 10 MW campus at SP15 drawing the same power every hour of 2019: what was its day-ahead energy bill, and its tons "
                        "of CO2 at CAISO's average rate?")
        self.assertEqual(card.get("id"), "flat_load_dollars_tons", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual(n["hours"], 8660)
        self.assertAlmostEqual(n["caiso_usd"], 30 * 10 * 8660)
        self.assertAlmostEqual(n["caiso_t"], 200 * 10 * 8660 / 1000)
        self.assertIn("CAISO at its SP15 hub USD 2.6 million and 17,320 t of CO2", card["subtitle"])
        self.assertIn("CAISO's SP15 hub alone, the hub the question names", card["why"])

    def test_np15_and_the_mean_of_both(self):
        self.assertAlmostEqual(self.ask("What did a flat 10 MW load at NP15 pay for day-ahead energy in 2019?")["numbers"]["caiso_usd"],
                               40 * 10 * 8760)
        self.assertAlmostEqual(self.ask("What did a flat 10 MW load in CAISO pay for day-ahead energy in 2019?")["numbers"]["caiso_usd"],
                               35 * 10 * 8760)

    def test_the_hubs_are_put_back(self):
        self.ask("What did a flat 10 MW load at NP15 pay for day-ahead energy in 2019?")
        self.assertEqual(len(q.HUBS["CAISO"]), 2)


if __name__ == "__main__":
    unittest.main()
