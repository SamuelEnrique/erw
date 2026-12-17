"""Chain 910 (session 23104): an ERCOT hub's prices by hour of the day (the twelfth thirty's ne03, "On an average summer 2025 day, which hour
carried the highest day-ahead price at ERCOT's North hub?", given the summer's single highest hour; and its ne01, "What was the average
day-ahead minus real-time spread at ERCOT's West hub in July 2025, by hour of the day?", taken by no answer).

Pinned on a MADE-UP copy of ercot_all_hub_prices_history written here: ERCOT's West hub, July 2019 (Central daylight time all month, so a
local day begins at 05:00Z), and 1 August so that July is over. The day-ahead price of the hour beginning at local hour h is 10 + h, but 100 at 19:00; each real-time interval
is 10 + h, but 40 in the hour beginning 21:00. So: day-ahead highest at 19:00 (100), lowest at 00:00 (10); real-time highest at 21:00
(40), lowest at 00:00 (10); the spread highest at 19:00 (100 - 29 = 71), lowest at 21:00 (31 - 40 = -9). A single hour asked of a year
stays with ercot_hub_price; a rank past the first is refused by name. No warehouse table, no network and no model.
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

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
Z = "%Y-%m-%dT%H:%M:%SZ"


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23104): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        t = dt.datetime(2019, 7, 1, 5)
        while t < dt.datetime(2019, 8, 2, 5):      # a day past July, so the month is over in the table
            h = (t - dt.timedelta(hours=5)).hour
            vals = [("spp_dam", t, 100.0 if h == 19 else 10.0 + h)]
            vals += [("spp_rtm", t + dt.timedelta(minutes=15 * k), 40.0 if h == 21 else 10.0 + h) for k in range(4)]
            for variable, ts, v in vals:
                r = dict.fromkeys(COLS, "")
                r.update({"entity": "ercot:HB_WEST", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                          "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_WEST", "source": "made-up",
                          "retrieved_at": "2026-12-15T12:00:00Z"})
                f.write(",".join(r[c] for c in COLS) + "\n")
            t += dt.timedelta(hours=1)


class TheHourOfTheDay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question, module="ercot_hub_hour"):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            card = engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)
        if module:
            self.assertEqual(card.get("id"), module, card.get("refusal"))
            self.assertTrue(card["reproduced"]["python_all_matched"])
        return card

    def test_ne01_the_spread_by_hour(self):
        card = self.ask("What was the average day-ahead minus real-time spread at ERCOT's West hub in July 2019, by hour of the day?")
        n = card["numbers"]
        self.assertEqual((n["gap_high_hour"], n["gap_high_usd"], n["gap_low_hour"], n["gap_low_usd"]), (19, 71.0, 21, -9.0))
        self.assertEqual(card["subtitle"], "On the average day of July 2019 at ERCOT's West hub, the mean day-ahead less real-time spread was highest "
                                           "in the hour beginning 19:00 Central, USD 71.00 per MWh, and lowest in the hour beginning 21:00, USD -9.00, "
                                           "over 31 days")

    def test_ne03_wording_the_day_ahead_peak_hour(self):
        card = self.ask("On the average day of July 2019, which hour carried the highest day-ahead price at ERCOT's West hub?")
        n = card["numbers"]
        self.assertEqual((n["dam_high_hour"], n["dam_high_usd"], n["dam_low_hour"], n["dam_low_usd"]), (19, 100.0, 0, 10.0))
        self.assertTrue(card["subtitle"].startswith("On the average day of July 2019 at ERCOT's West hub, the mean day-ahead price was highest in "
                                                    "the hour beginning 19:00 Central, USD 100.00 per MWh"), card["subtitle"])

    def test_the_lowest_real_time_hour_leads_when_asked(self):
        card = self.ask("In July 2019, which hour of the day had the lowest real-time price at ERCOT's West hub on average?")
        self.assertTrue(card["subtitle"].startswith("On the average day of July 2019 at ERCOT's West hub, the mean real-time price was lowest in the "
                                                    "hour beginning 00:00 Central, USD 10.00 per MWh, and highest in the hour beginning 21:00, USD 40.00"),
                        card["subtitle"])

    def test_a_single_hour_stays_with_the_price_answer_and_a_second_rank_is_refused(self):
        card = self.ask("In which hour of July 2019 was ERCOT's West hub day-ahead price highest?", module=None)
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        card = self.ask("In July 2019, which hour of the day had the second-highest day-ahead price at ERCOT's West hub?", module=None)
        self.assertIn("a rank other than the first", card.get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
