"""Chain 910 (session 23149): a CAISO hub's hours past a price level, and the hours one hub's price exceeded another's by more than a
level (the fourteenth thirty's pe02, "In how many hours of 2025 did NP15's day-ahead price exceed SP15's by more than $10/MWh?", refused
for naming two hubs; and "did NP15's day-ahead price exceed $100/MWh?" was given the year's hours below zero instead).

On a MADE-UP iso_hub_prices_history written here: every hour of 2018 on California's standard time (UTC-8), SP15 at 30 and NP15 at 25 plus
the local hour of the day (25 to 48). So NP15 less SP15 runs from -5 to 18 each day: more than 10 in 8 hours a day (2,920), above 0 in 18
(6,570), below in 5 (1,825), equal in 1 (365), a mean of 6.5. NP15 is above 45 in 3 hours a day and at least 45 in 4. No warehouse table, no
network and no model.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLS = ["entity", "variable", "ts_utc", "value", "unit", "market", "node", "source", "retrieved_at"]


def write(folder):
    with open(os.path.join(folder, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23149): hub prices, every value invented\n# Retrieved: 20200105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for i in range(8760):
            local = dt.datetime(2018, 1, 1) + dt.timedelta(hours=i)
            utc = (local + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%SZ")
            for node, v in (("TH_SP15_GEN-APND", 30), ("TH_NP15_GEN-APND", 25 + local.hour)):
                f.write(f"caiso:{node},lmp_dam,{utc},{v},USD/MWh,caiso_dam,{node},made-up,2020-01-05T00:00:00Z\n")


class LevelAndGap(unittest.TestCase):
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

    def test_pe02_wording(self):
        card = self.ask("In how many hours of 2018 did NP15's day-ahead price exceed SP15's by more than $10/MWh?")
        self.assertEqual(card.get("id"), "hub_price_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["level_hours"], n["above_hours"], n["negative_hours"], n["max_usd"], n["min_usd"]), (2920, 6570, 1825, 18.0, -5.0))
        self.assertAlmostEqual(n["mean_usd"], 6.5)
        self.assertTrue(card["subtitle"].startswith("In 2018, the day-ahead price at CAISO's NP15 hub exceeded SP15's by more than USD 10 per MWh in "
                                                    "2,920 of all 8,760 hours, both hubs held in each; NP15 was above SP15 in 6,570 hours and below it "
                                                    "in 1,825, equal in 365; the widest gap of NP15 over SP15 was USD 18.00, on 1 January 2018; the "
                                                    "widest of SP15 over NP15, USD 5.00, on 1 January 2018; and the mean gap, NP15 less SP15, was USD "
                                                    "6.50"), card["subtitle"])

    def test_the_other_way_round(self):
        n = self.ask("In how many hours of 2018 did SP15's day-ahead price exceed NP15's by at least $5?")["numbers"]
        self.assertEqual((n["level_hours"], n["above_hours"]), (365, 1825))

    def test_one_hub_past_a_level(self):
        card = self.ask("In how many hours of 2018 did NP15's day-ahead price exceed $45/MWh?")
        self.assertEqual(card["numbers"]["level_hours"], 1095)
        self.assertTrue(card["subtitle"].startswith("In 2018, the day-ahead price at CAISO's NP15 hub was above USD 45 per MWh in 1,095 of all 8,760 "
                                                    "hours; its highest hour"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(self.ask("In how many hours of 2018 was NP15's day-ahead price at least $45?")["numbers"]["level_hours"], 1460)

    def test_what_stays_refused(self):
        for q, said in (("In how many hours of 2018 did NP15's day-ahead price differ from SP15's by more than $10?", "does not ask by how much"),
                        ("In how many hours of 2018 was NP15's day-ahead price between $20 and $40?", "more than one price level"),
                        ("In how many hours of 2018 did NP15's day-ahead price hit $45?", "does not say whether the hours above it or below it")):
            self.assertIn(said, self.ask(q).get("refusal") or "", q)


if __name__ == "__main__":
    unittest.main()
