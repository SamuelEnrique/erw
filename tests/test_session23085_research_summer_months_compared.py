"""Session 23085 (chain 910): June to August of a year is that year's summer, and "compare with the same months of" sets years against each
other (the tenth thirty's lb05).

"How did ERCOT North's average day-ahead price over June to August 2025 compare with the same months of 2024?" was refused as naming more
than one month. For the two answers that read a summer (ERCOT's hubs and CAISO's), "June to August 2025" (through, and; or "June, July and
August 2025") is now read as the summer of 2025 (research_common.summer_span), in the engine's pick and in the answer. In the engine,
"compare with" is a comparison word as "compared with" is, and "the same months of" a later side are small words of that side.

On test 23046's made-up table (ERCOT's North hub: the summer of 2018 day-ahead 50, real-time 40 but one interval of 300; June to August of
2019 day-ahead 80, real-time 70); no table of the warehouse, no network and no model.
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
from research_common import summer_span  # noqa: E402
from test_session23046_research_ercot_hub_summer import write  # noqa: E402

LB05 = "How did ERCOT North's average day-ahead price over June to August 2025 compare with the same months of 2024?"


class TheWords(unittest.TestCase):
    def test_june_to_august_is_the_summer(self):
        for q, want in (("over June to August 2025?", "over the summer of 2025?"),
                        ("from June through August 2024", "from the summer of 2024"),
                        ("in June, July and August 2023", "in the summer of 2023"),
                        ("in June, July, and August of 2022", "in the summer of 2022")):
            self.assertEqual(summer_span(q), want)
        for q in ("over June to September 2025", "in June 2025", "June to August", "over July and August 2025"):
            self.assertEqual(summer_span(q), q)

    def test_the_sides(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            self.assertEqual([s for s, _ in engine.sides_named(LB05, hub)], ["2025", "2024"])
            got = engine.sides_named("How did the average real-time price at ERCOT's North hub in 2025 compare with 2024?", hub)
            self.assertEqual([s for s, _ in got], ["2025", "2024"])
            self.assertIsNone(engine.sides_named("How did the average real-time prices at ERCOT's North hub in 2025 and in 2024 compare?", hub))

    def test_the_picks(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            self.assertEqual(engine.pick(LB05)[0].NAME, "ercot_hub_price")
            self.assertEqual(engine.pick("What was the average day-ahead price at CAISO's SP15 hub from June through August 2025?")[0].NAME,
                             "hub_price_year")


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_summer_against_the_same_months(self):
        card = self.ask(LB05.replace("2025", "2019").replace("2024", "2018"))
        self.assertEqual(card["id"], "ercot_hub_price")
        self.assertEqual(card["sides"], ["2019", "2018"])
        self.assertIn("averaged USD 80.00 per MWh over the summer of 2019 (June, July and August)", card["subtitle"])
        self.assertIn("averaged USD 50.00 per MWh over the summer of 2018 (June, July and August)", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_the_months_named_alone(self):
        card = self.ask("What was ERCOT North's average day-ahead price over June, July and August 2018?")
        self.assertEqual(card["id"], "ercot_hub_price")
        self.assertIn("averaged USD 50.00 per MWh over the summer of 2018 (June, July and August)", card["subtitle"])

    def test_other_months_are_read_since_session_23125(self):
        # session 23125 (the thirteenth thirty's oe03): a span of months other than the summer is read as the year is, cut to its months;
        # until then it was refused as naming more than one month. A span the table does not hold whole is still refused by name
        card = self.ask("What was ERCOT North's average day-ahead price over June to September 2018?")
        self.assertEqual(card["id"], "ercot_hub_price", card.get("refusal"))
        self.assertIn("over June to September 2018", card["subtitle"])
        card = self.ask("What was ERCOT North's average day-ahead price over June to September 2017?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("under 99 percent", card["refusal"])


if __name__ == "__main__":
    unittest.main()
