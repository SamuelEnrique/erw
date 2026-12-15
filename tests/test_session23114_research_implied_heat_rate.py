"""Chain 910 (session 23114): an ERCOT hub's implied heat rate against Henry Hub gas (the twelfth thirty's nb04, "What implied heat rate did
ERCOT's North hub day-ahead price and Henry Hub gas give over 2025?", taken by the spot price answer and given the latest Henry Hub day).

Pinned on MADE-UP copies of ercot_all_hub_prices_history and eia_fuel_spot_prices written here: ERCOT's North hub, every hour of July 2019
(Central daylight time) at 30 but 60 in every hour of 10 July; Henry Hub at 3.00 on each weekday of July 2019 but 2.00 on Friday 5 July, so
the weekend after it reads 2.00 too. No warehouse table, no network and no model.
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


def write(folder):
    def out(f, ent, var, ts, v):
        r = dict.fromkeys(COLS, "")
        r.update({"entity": ent, "variable": var, "ts_utc": ts, "value": str(v), "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
        f.write(",".join(r[c] for c in COLS) + "\n")
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23114): ERCOT hub prices, every value invented\n" + ",".join(COLS) + "\n")
        t = dt.datetime(2019, 7, 1, 5)
        while t < dt.datetime(2019, 8, 1, 5):
            out(f, "ercot:HB_NORTH", "spp_dam", t.strftime("%Y-%m-%dT%H:%M:%SZ"), 60.0 if (t - dt.timedelta(hours=5)).day == 10 else 30.0)
            t += dt.timedelta(hours=1)
    with open(os.path.join(folder, "eia_fuel_spot_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23114): Henry Hub spot prices, every value invented\n" + ",".join(COLS) + "\n")
        d = dt.date(2019, 7, 1)
        while d <= dt.date(2019, 7, 31):
            if d.weekday() < 5:
                out(f, "eia:henry_hub", "spot_price", d.isoformat() + "T00:00:00Z", 2.0 if d.day == 5 else 3.0)
            d += dt.timedelta(days=1)


class TheHeatRate(unittest.TestCase):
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

    def test_nb04_the_mean_of_the_days_and_the_ratio_of_the_means(self):
        card = self.ask("What implied heat rate did ERCOT's North hub day-ahead price and Henry Hub gas give over July 2019?")
        self.assertEqual(card.get("id"), "implied_heat_rate", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        dam, gas = (30 * 30 + 60) / 31, (22 * 3 + 2) / 23
        self.assertEqual((n["days"], n["gas_trading_days"], n["high_day"], n["low_day"]), (31, 23, "2019-07-10", "2019-07-01"))
        self.assertAlmostEqual(n["mean_heat_rate"], (27 * 10 + 20 + 3 * 15) / 31, 9)
        self.assertAlmostEqual(n["ratio_of_means"], dam / gas, 9)
        self.assertEqual(card["subtitle"], f"Over July 2019, ERCOT's North hub's day-ahead price gave an implied heat rate of {335 / 31:.2f} MMBtu per MWh "
                                           f"against Henry Hub gas, the mean of 31 daily values; as a ratio of the means, USD {dam:.2f} per MWh over USD "
                                           f"{gas:.2f} per MMBtu, it is {dam / gas:.2f}. Its highest day was 20.00 on 10 July 2019 and its lowest 10.00 "
                                           "on 1 July 2019")

    def test_no_hub_named_and_refusals(self):
        card = self.ask("What was ERCOT's implied heat rate in July 2019?")
        self.assertIn("ERCOT's hub average", card.get("refusal") or "")      # the made-up table holds the North hub alone
        self.assertIn("not over in the table", self.ask("What was the implied heat rate at ERCOT's North hub in August 2019?").get("refusal") or "")
        self.assertNotEqual(self.ask("What is the heat rate of ERCOT's combined-cycle plants?").get("id"), "implied_heat_rate")


if __name__ == "__main__":
    unittest.main()
