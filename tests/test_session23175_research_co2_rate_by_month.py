"""Chain 910 (session 23175): a grid's CO2 rate by month, the month asked ranked, and one ERCOT hub's day-ahead price in that month (the sixteenth
thirty's ra04, "In which month of 2025 was ERCOT's grid CO2 rate highest on average, in kg per MWh, and what did the North hub's day-ahead
price average that month?", given the month of the highest price with the year's rate).

On MADE-UP tables written here, 2019 on the UTC clock. carbon_intensity_hourly: ERCO's rate in every hour of a month is 100 plus ten times the
month's number (January 110), but July 500; December holds only its first 600 hours (under 99 percent, not ranked). So eleven months are
ranked, July the highest at 500 and January the lowest at 110. ercot_all_hub_prices_history: the North hub's day-ahead price is the month's
number in each hour (July 7), the Houston hub's 50. No warehouse table, no network, no model.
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

YEAR = 2019
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)) for i in range(8760)]
READ = "2020-02-02T02:02:02Z"
Z = "%Y-%m-%dT%H:%M:%SZ"
DEC_KEPT = 600


def write(folder, table, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23175): every value invented\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder):
    dec = [t for t in TS if t.month == 12][DEC_KEPT:]
    rate = [("eia930:ERCO", "intensity_demand", t.strftime(Z), 500 if t.month == 7 else 100 + 10 * t.month, READ) for t in TS if t not in set(dec)]
    write(folder, "carbon_intensity_hourly", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rate)
    hubs = [(t.strftime(Z), t.month, "ercot_dam", "HB_NORTH", YEAR, READ) for t in TS] + [(t.strftime(Z), 50, "ercot_dam", "HB_HOUSTON", YEAR, READ) for t in TS]
    write(folder, "ercot_all_hub_prices_history", ["ts_utc", "value", "market", "node", "year", "retrieved_at"], hubs)
    write(folder, "iso_dam_hub_prices", ["ts_utc", "value", "market", "node", "retrieved_at"], [])
    write(folder, "iso_hub_prices_history", ["ts_utc", "value", "market", "node", "retrieved_at"], [])


class ByMonth(unittest.TestCase):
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

    def test_ra04_wording(self):
        card = self.ask(f"In which month of {YEAR} was ERCOT's grid CO2 rate highest on average, in kg per MWh, and what did the North hub's "
                        "day-ahead price average that month?")
        self.assertEqual(card.get("id"), "grid_co2_rate", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["ercot_months_ranked"], n["ercot_top_month"], n["ercot_top_month_kg_mwh"], n["ercot_low_month"], n["ercot_low_month_kg_mwh"],
                          n["hub_month"], n["hub_hours"], n["hub_usd_mwh"]), (11, f"{YEAR}-07", 500.0, f"{YEAR}-01", 110.0, f"{YEAR}-07", 744, 7.0))
        self.assertTrue(card["subtitle"].startswith(f"In {YEAR}, on ERCOT's grid the month with the highest average CO2 rate was July {YEAR}, 500.0 kg "
                                                    f"per MWh (0.500 t), and the lowest January {YEAR}, 110.0 kg (11 months ranked"), card["subtitle"])
        self.assertIn(f"In July {YEAR} the day-ahead price at ERCOT's North hub averaged USD 7.00 per MWh over 744 hours", card["subtitle"])

    def test_the_lowest_first_and_another_hub(self):
        card = self.ask(f"In which month of {YEAR} was ERCOT's grid CO2 rate lowest, and what did the Houston hub's day-ahead price average in that month?")
        self.assertEqual(card.get("id"), "grid_co2_rate", card.get("refusal"))
        self.assertEqual((card["numbers"]["hub_month"], card["numbers"]["hub_usd_mwh"]), (f"{YEAR}-01", 50.0))
        self.assertIn("the month with the lowest average CO2 rate was January", card["subtitle"])
        n = self.ask(f"What was ERCOT's grid CO2 rate in each month of {YEAR}?")["numbers"]
        self.assertEqual((n["ercot_top_month"], n["ercot_months_ranked"]), (f"{YEAR}-07", 11))
        self.assertNotIn("hub_month", n)

    def test_what_stays_as_it_was_or_refused(self):
        self.assertEqual(engine.pick(f"In which month of {YEAR} was the day-ahead price at ERCOT's North hub highest?")[0].NAME, "ercot_hub_price")
        n = self.ask(f"What was ERCOT's average grid CO2 rate in {YEAR}, in kg per MWh?")["numbers"]
        self.assertNotIn("ercot_top_month", n)
        card = self.ask(f"What was ERCOT's grid CO2 rate in {YEAR}, in kg per MWh, and the price of power?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("asks for a price beside the CO2 rate", card["refusal"])
        card = self.ask(f"What was the grid CO2 rate in Houston in {YEAR}, in kg per MWh?")
        self.assertIn("reads Houston only as ERCOT's Houston hub", card.get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
