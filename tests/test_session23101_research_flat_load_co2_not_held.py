"""Chain 910 (session 23101): "the same power every hour" is a flat load, and a flat load's dollars are given when its grid's CO2 rate is
not held (the eleventh thirty's mc01, "A 250 MW load drawing the same power every hour in SPP during 2025: what was its day-ahead energy
bill, and its CO2 in tons at the average rate?", taken by no answer, then refused whole because SPP's hourly CO2 rate is held in 7,679 of
2025's 8,760 hours).

When dollars and tons are asked and no grid named holds the rate in 95 percent of the hours while each holds its price, the dollars are
given and the CO2 is named in the first sentence as not held, with its counts; no missing hour is filled. On test 23013's MADE-UP tables
(SPP's hubs 10 and 14 in every hour of 2019; SWPP's rate 500 kg per MWh in its first 8,000 hours only, or in all). No warehouse table, no
network, no model.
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
from test_session23013_research_flat_load_dollars_tons import YEAR, tables  # noqa: E402

MC01_MADE_UP = (f"A 250 MW load drawing the same power every hour in SPP during {YEAR}: what was its day-ahead energy bill, and its CO2 in tons at "
                "the average rate?")


def ask(question, **kw):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
        tables(d, **kw)
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class CO2NotHeld(unittest.TestCase):
    def test_mc01_gets_its_dollars_and_the_co2_named(self):
        card = ask(MC01_MADE_UP, swpp_rate_hours=8000)
        self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["numbers"]["spp_usd"], 26280000.0)
        self.assertNotIn("spp_t", card["numbers"])
        self.assertTrue(card["subtitle"].endswith("Its CO2 is not given: SPP's hourly CO2 rate is held in 8,000 of the period's 8,760 hours, under "
                                                  "the 95 percent this answer needs, and no missing hour is filled"), card["subtitle"])
        self.assertIn("so neither is given", card["why"])

    def test_with_the_rate_held_both_are_given_as_before(self):
        card = ask(MC01_MADE_UP, swpp_rate_hours=8760)
        self.assertEqual(card["numbers"]["spp_t"], 1095000.0)
        self.assertNotIn("Its CO2 is not given", card["subtitle"])

    def test_tons_alone_stay_refused(self):
        card = ask(f"How many tons of CO2 would a constant 80 MW load have carried in SPP in {YEAR} at the grid's average rate?", swpp_rate_hours=8000)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("8,000 of 8,760 hours", card["refusal"])

    def test_the_same_power_words_go_to_the_flat_load(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            for q in (MC01_MADE_UP, "What did a 50 MW steady load in ERCOT pay for day-ahead energy in 2025?"):
                self.assertEqual(engine.pick(q)[0].NAME, "flat_load_dollars_tons", q)


if __name__ == "__main__":
    unittest.main()
