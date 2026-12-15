"""Chain 910 (session 23111): the days an ERCOT hub's price went past a level (the twelfth thirty's na02, "On how many days of 2025 did the
day-ahead price at ERCOT's South hub go above $250/MWh in at least one hour?", refused at the pick for "how many days"), and a count of hours
asked of the day-ahead price alone led by the day-ahead count (the eleventh thirty's ma08, which gave it last).

Pinned on a MADE-UP copy of ercot_all_hub_prices_history written here: ERCOT's West hub, July 2019 and 1 August (Central daylight time),
day-ahead 20 in every hour but 300 in the hour from 18:00 of 3, 10 and 17 July; real-time 20 in every interval but 500 in the interval from
12:00 of 5 July and -5 in the interval from 04:00 of 10 July. No warehouse table, no network and no model.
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
        f.write("# MADE UP for a test (chain 910, session 23111): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        t = dt.datetime(2019, 7, 1, 5)
        while t < dt.datetime(2019, 8, 2, 5):
            local = t - dt.timedelta(hours=5)
            vals = [("spp_dam", t, 300.0 if local.day in (3, 10, 17) and local.month == 7 and local.hour == 18 else 20.0)]
            for k in range(4):
                q = t + dt.timedelta(minutes=15 * k)
                lq = q - dt.timedelta(hours=5)
                v = 500.0 if (lq.month, lq.day, lq.hour, lq.minute) == (7, 5, 12, 0) else -5.0 if (lq.month, lq.day, lq.hour, lq.minute) == (7, 10, 4, 0) else 20.0
                vals.append(("spp_rtm", q, v))
            for variable, ts, v in vals:
                r = dict.fromkeys(COLS, "")
                r.update({"entity": "ercot:HB_WEST", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                          "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_WEST", "source": "made-up",
                          "retrieved_at": "2026-12-15T12:00:00Z"})
                f.write(",".join(r[c] for c in COLS) + "\n")
            t += dt.timedelta(hours=1)


class TheDays(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            card = engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)
        return card

    def test_na02_days_above_a_level(self):
        card = self.ask("On how many days of July 2019 did the day-ahead price at ERCOT's West hub go above $250/MWh in at least one hour?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["days_held"], n["dam_days_past"], n["rtm_days_past"]), (31, 3, 1))
        self.assertEqual(card["subtitle"], "In July 2019, the day-ahead price at ERCOT's West hub was above USD 250 per MWh in at least one hour on 3 of "
                                           "the 31 days held (3 hours in all), and the real-time price in at least one 15-minute interval on 1 day")

    def test_days_below_zero_real_time_leads(self):
        card = self.ask("On how many days of July 2019 was the real-time price at ERCOT's West hub below zero?")
        self.assertTrue(card["subtitle"].startswith("In July 2019, the real-time price at ERCOT's West hub was below zero in at least one 15-minute "
                                                    "interval on 1 of the 31 days held, and the day-ahead price in at least one hour on 0 days"),
                        card["subtitle"])

    def test_no_level_is_refused(self):
        self.assertIn("counts days and names no level", self.ask("How many days of July 2019 had a day-ahead price at ERCOT's West hub?").get("refusal") or "")

    def test_ma08_hours_of_the_day_ahead_price_lead(self):
        card = self.ask("In how many hours of July 2019 was the day-ahead price at ERCOT's West hub above $250/MWh?")
        self.assertTrue(card["subtitle"].startswith("In July 2019, the day-ahead price at ERCOT's West hub was above USD 250 per MWh in 3 of its 744 "
                                                    "hours; the real-time price was above it in 1 of its 2,976 15-minute intervals"), card["subtitle"])
        card = self.ask("In how many hours of July 2019 was the price at ERCOT's West hub below zero?")
        self.assertTrue(card["subtitle"].startswith("In July 2019, the real-time price at ERCOT's West hub was below zero in 1 of its 2,976"), card["subtitle"])


if __name__ == "__main__":
    unittest.main()
