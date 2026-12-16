"""Chain 910 (session 23181): "top", "surpass", "break through", "go past" and "cross" name a level in dollars as "above" does (the sixteenth
thirty's ra01, "On how many days of 2025 did the real-time price at ERCOT's South hub top $1,000/MWh in at least one 15-minute interval?",
refused as naming no level).

On session 23111's MADE-UP ercot_all_hub_prices_history (its write is imported): ERCOT's West hub in July 2019, day-ahead 20 but 300 in one
hour of 3, 10 and 17 July; real-time 20 but 500 in one interval of 5 July. So the days past USD 250 are 3 day-ahead and 1 real-time; past USD
400, 0 and 1. No warehouse table, no network, no model.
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
import q_ercot_hub_price  # noqa: E402
from test_session23111_research_hub_days_past import write  # noqa: E402


class TopALevel(unittest.TestCase):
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

    def test_ra01_wording(self):
        card = self.ask("On how many days of July 2019 did the real-time price at ERCOT's West hub top $400/MWh in at least one 15-minute interval?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["days_held"], n["dam_days_past"], n["rtm_days_past"]), (31, 0, 1))
        self.assertTrue(card["subtitle"].startswith("In July 2019, the real-time price at ERCOT's West hub was above USD 400 per MWh in at least one "
                                                    "15-minute interval on 1 of the 31 days held"), card["subtitle"])

    def test_the_other_verbs(self):
        for verb in ("surpass", "break through", "go past", "cross", "topped"):
            self.assertEqual(q_ercot_hub_price.threshold_of(f"On how many days did the West hub's price {verb} $250/MWh?"), 250.0, verb)
        n = self.ask("On how many days of July 2019 did the day-ahead price at ERCOT's West hub surpass $250/MWh in at least one hour?")["numbers"]
        self.assertEqual((n["dam_days_past"], n["rtm_days_past"]), (3, 1))

    def test_top_with_no_dollars_is_no_level(self):
        self.assertIsNone(q_ercot_hub_price.threshold_of("Which were the top 10 hours of the day-ahead price at ERCOT's West hub in July 2019?"))
        self.assertIsNone(q_ercot_hub_price.threshold_of("Which were the top hubs in July 2019?"))


if __name__ == "__main__":
    unittest.main()
