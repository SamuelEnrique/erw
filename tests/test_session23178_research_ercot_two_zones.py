"""Chain 910 (session 23178): two or more ERCOT load zones named are set against each other alone (the sixteenth thirty's rd04, "How far apart
were ERCOT's Houston and West load zones in average real-time price over 2025?", given the highest and lowest of the four zones).

On session 23110's MADE-UP ercot_zone_prices_history (its write is imported): day-ahead each hour of ERCOT's operating year 2019, LZ_WEST at
40, LZ_HOUSTON with mean 33, LZ_NORTH at 25, LZ_SOUTH at 20, LZ_RAYBN in half the year only (not ranked). So Houston and West are USD 7 apart,
West the higher; North and South USD 5; Rayburn named is refused by name. No warehouse table, no network, no model.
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
from test_session23110_research_ercot_zone_price import write  # noqa: E402


class TwoZones(unittest.TestCase):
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

    def test_rd04_wording_day_ahead(self):
        card = self.ask("How far apart were ERCOT's Houston and West load zones in average day-ahead price over 2019?")
        self.assertEqual(card.get("id"), "ercot_zone_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["zones"], n["high_zone"], n["low_zone"], round(n["apart_usd"], 6)), (2, "LZ_WEST", "LZ_HOUSTON", 7.0))
        self.assertEqual(card["subtitle"], "Over ERCOT's operating year 2019, the mean day-ahead price was USD 40.00 per MWh in West (LZ_WEST) and "
                                           "USD 33.00 in Houston (LZ_HOUSTON), USD 7.00 apart, West the higher")
        self.assertIn("The zones not asked, for comparison: North (LZ_NORTH) USD 25.00; South (LZ_SOUTH) USD 20.00", card["why"])

    def test_two_others_and_the_ranking_unchanged(self):
        n = self.ask("How far apart were ERCOT's North and South load zones in average day-ahead price in 2019?")["numbers"]
        self.assertEqual((n["high_zone"], n["low_zone"], round(n["apart_usd"], 6)), ("LZ_NORTH", "LZ_SOUTH", 5.0))
        n = self.ask("Which ERCOT load zone had the highest average day-ahead price in 2019?")["numbers"]
        self.assertEqual((n["zones"], n["high_zone"], n["low_zone"]), (4, "LZ_WEST", "LZ_SOUTH"))

    def test_a_zone_not_ranked_is_refused_by_name(self):
        card = self.ask("How far apart were ERCOT's Rayburn and West load zones in average day-ahead price in 2019?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("the question names Rayburn (LZ_RAYBN), not ranked for 2019", card["refusal"])


if __name__ == "__main__":
    unittest.main()
