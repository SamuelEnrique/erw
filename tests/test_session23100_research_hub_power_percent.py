"""Chain 910 (session 23100): "Houston hub real-time power" read as the hub's price, a percent asked of two sides given in the first
sentence, and the hub named beside the figure when the sides are years (the eleventh thirty's mb04, "How much higher or lower was Houston
hub real-time power in ERCOT in 2025 than in 2023, in percent?", taken by no answer).

Pinned on a MADE-UP copy of ercot_all_hub_prices_history written here (every price invented): ERCOT's Houston hub, the whole of 2018 and
2019 in Central time and one day of 2020, day-ahead 42 and real-time 40 in 2018, day-ahead 33 and real-time 30 in 2019 and 2020. No
warehouse table, no network and no model.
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
MB04_MADE_UP = "How much higher or lower was Houston hub real-time power in ERCOT in 2019 than in 2018, in percent?"


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23100): ERCOT hub prices, every value invented\n# Retrieved: 20200105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(variable, t, value):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_HOUSTON", "variable": variable, "ts_utc": t.strftime(Z), "value": str(value), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_HOUSTON", "source": "made-up",
                      "retrieved_at": "2020-01-05T00:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        t = dt.datetime(2018, 1, 1, 6)      # midnight Central standard time
        while t < dt.datetime(2020, 1, 2, 6):
            first = t < dt.datetime(2019, 1, 1, 6)
            row("spp_dam", t, 42.0 if first else 33.0)
            for k in range(4):
                row("spp_rtm", t + dt.timedelta(minutes=15 * k), 40.0 if first else 30.0)
            t += dt.timedelta(hours=1)


class HubPowerPercent(unittest.TestCase):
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

    def test_mb04_wording_gives_the_percent_and_the_hub(self):
        card = self.ask(MB04_MADE_UP)
        self.assertEqual(card["id"], "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["numbers"]["sides_pct"], -25.0)
        self.assertEqual(card["subtitle"], "Mean real-time price over the year (ERCOT's Houston hub): 2019 USD 30.00 per MWh; 2018 USD 40.00 per MWh. "
                                           "The larger less the smaller: USD 10.00 per MWh (2018 the larger); 2019 was 25.0% below 2018")

    def test_the_first_side_named_is_set_against_the_second(self):
        card = self.ask("How much higher was the Houston hub real-time price in ERCOT in 2018 than in 2019, in %?")
        self.assertTrue(card["subtitle"].endswith("; 2018 was 33.3% above 2019"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_percent_unless_asked(self):
        card = self.ask("How much higher was the Houston hub real-time price in ERCOT in 2018 than in 2019?")
        self.assertNotIn("sides_pct", card["numbers"])
        self.assertNotIn("% ", card["subtitle"] + " ")

    def test_real_time_power_without_a_hub_is_not_a_price(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            mod, _ = engine.pick("How much ERCOT real-time power was drawn in 2019?")
        self.assertNotEqual(getattr(mod, "NAME", None), "ercot_hub_price")


if __name__ == "__main__":
    unittest.main()
