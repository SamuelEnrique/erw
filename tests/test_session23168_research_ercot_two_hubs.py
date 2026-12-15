"""Chain 910 (session 23168): the hours one ERCOT hub's price was above another's by more than a margin (the fifteenth thirty's qe01, "In 2025,
in how many hours did the day-ahead price at ERCOT's Houston hub exceed the West hub's by more than $20/MWh?", refused for naming two hubs).

On a MADE-UP ercot_all_hub_prices_history written here for July 2019 and 1 August (Central prevailing time): the Houston hub's price is 50 in
the hours beginning 17:00, 18:00 and 19:00 Central and 30 in every other hour; the West hub's is 25 in every hour; real-time the same in each
15-minute interval. So in July 2019 Houston is above West by 25 in 3 x 31 = 93 hours and by 5 in the other 651; the mean gap is
(93 x 25 + 651 x 5) / 744 = 7.5. More than $20: 93 hours; more than $25: none; at least $25: 93. No warehouse table, no network, no model.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
Z = "%Y-%m-%dT%H:%M:%SZ"
TZ = ZoneInfo("America/Chicago")
START = dt.datetime(2019, 7, 1, 5, tzinfo=dt.timezone.utc)
END = dt.datetime(2019, 8, 2, 5, tzinfo=dt.timezone.utc)      # a day past the month, so that July is over in the table


def price(hub, t):
    return (50.0 if 17 <= t.astimezone(TZ).hour <= 19 else 30.0) if hub == "HB_HOUSTON" else 25.0


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23168): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for hub in ("HB_HOUSTON", "HB_WEST"):
            t = START
            while t < END:
                for variable, ts in [("spp_dam", t)] + [("spp_rtm", t + dt.timedelta(minutes=15 * k)) for k in range(4)]:
                    r = dict.fromkeys(COLS, "")
                    r.update({"entity": f"ercot:{hub}", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(price(hub, t)), "unit": "USD/MWh",
                              "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": hub, "source": "made-up",
                              "retrieved_at": "2026-12-15T12:00:00Z"})
                    f.write(",".join(r[c] for c in COLS) + "\n")
                t += dt.timedelta(hours=1)


class TwoHubs(unittest.TestCase):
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

    def test_qe01_wording(self):
        card = self.ask("In July 2019, in how many hours did the day-ahead price at ERCOT's Houston hub exceed the West hub's by more than $20/MWh?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["paired"], n["slots_period"], n["above_margin"], n["above_zero"], n["below_zero"], n["gap_mean_usd"], n["gap_max_usd"]),
                         (744, 744, 93, 744, 0, 7.5, 25.0))
        self.assertEqual(n["gap_max_time"], "2019-07-01 17:00")      # the first of the widest
        self.assertTrue(card["subtitle"].startswith("In July 2019, ERCOT's day-ahead price at the Houston hub was more than $20 per MWh above the West "
                                                    "hub's in 93 of the 744 hours both hubs hold (12.5%"), card["subtitle"])

    def test_margins_at_least_below_and_real_time(self):
        q = "In July 2019, in how many hours was the day-ahead price at ERCOT's Houston hub more than $25 above the West hub's?"
        self.assertEqual(self.ask(q)["numbers"]["above_margin"], 0)
        q = "In July 2019, in how many hours was the day-ahead price at ERCOT's Houston hub at least $25 above the West hub's?"
        self.assertEqual(self.ask(q)["numbers"]["above_margin"], 93)
        q = "In July 2019, in how many hours was the day-ahead price at ERCOT's West hub more than $20 below the Houston hub's?"
        self.assertEqual(self.ask(q)["numbers"]["above_margin"], 93)
        n = self.ask("In July 2019, in how many real-time intervals was the price at ERCOT's Houston hub more than $20 above the West hub's?")["numbers"]
        self.assertEqual((n["paired"], n["above_margin"]), (2976, 372))

    def test_one_hub_is_as_before(self):
        n = self.ask("What was the mean day-ahead price at ERCOT's West hub in July 2019?")["numbers"]
        self.assertEqual(n["dam_mean_usd"], 25.0)
        self.assertNotIn("above_margin", n)


if __name__ == "__main__":
    unittest.main()
