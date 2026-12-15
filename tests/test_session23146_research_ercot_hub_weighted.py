"""Chain 910 (session 23146): an ERCOT hub's price weighted by ERCOT's solar or wind output in each hour (the fourteenth thirty's pb03,
"Weighting each day-ahead hour by ERCOT's solar output, what price did solar capture at the West hub in 2025, against the plain average?",
refused for "each day", read in "each day-ahead hour").

Pinned on MADE-UP tables written here, 1 July to 2 September 2019 (Central prevailing time). ercot_all_hub_prices_history, ERCOT's West
hub: day-ahead 10 in the hours starting midnight to 11 a.m. and 40 from noon, real-time one more in every interval. ercot_wind_solar_output_
hourly, ercot:system: solar 100 MW in the hours starting 10 a.m. to 3 p.m. and 0 in the others, wind 50 MW in every hour; July whole, August
only its first ten days. July's solar-weighted day-ahead price is (2 x 10 + 4 x 40) / 6 = 30.00 against a plain 25.00. No warehouse table,
no network, no model.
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
END = dt.datetime(2019, 9, 2, 5, tzinfo=dt.timezone.utc)


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23146): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(variable, ts, v):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_WEST", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_WEST", "source": "made-up",
                      "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        t = START
        while t < END:
            p = 10.0 if t.astimezone(TZ).hour < 12 else 40.0
            row("spp_dam", t, p)
            for k in range(4):
                row("spp_rtm", t + dt.timedelta(minutes=15 * k), p + 1)
            t += dt.timedelta(hours=1)
    with open(os.path.join(folder, "ercot_wind_solar_output_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23146): ERCOT wind and solar output, every value invented\n"
                "# Retrieved: 20261215T120000Z (UTC) by a test\n" + ",".join(COLS) + "\n")
        t = START
        while t < END:
            lt = t.astimezone(TZ)
            if lt.month == 7 or (lt.month == 8 and lt.day <= 10):
                for var, v in (("solar_generation_mw", 100.0 if 10 <= lt.hour <= 15 else 0.0), ("wind_generation_mw", 50.0)):
                    r = dict.fromkeys(COLS, "")
                    r.update({"entity": "ercot:system", "variable": var, "ts_utc": t.strftime(Z), "value": str(v), "unit": "MW", "freq": "PT1H",
                              "geo": "US-TX", "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
                    f.write(",".join(r[c] for c in COLS) + "\n")
            t += dt.timedelta(hours=1)


class Weighted(unittest.TestCase):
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

    def test_pb03_wording(self):
        card = self.ask("Weighting each day-ahead hour by ERCOT's solar output, what price did solar capture at the West hub in July 2019, "
                        "against the plain average?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertAlmostEqual(n["dam_weighted_usd"], 30.0)
        self.assertAlmostEqual(n["rtm_weighted_usd"], 31.0)
        self.assertEqual((n["dam_weighted_count"], n["rtm_weighted_count"]), (744, 2976))
        self.assertEqual(card["subtitle"], "Weighted by ERCOT's solar output in each hour, the day-ahead price at ERCOT's West hub over July 2019 was "
                                           "USD 30.00 per MWh, against a plain average of USD 25.00 over the same 744 hours: solar's hours captured "
                                           "120.0% of the average; the real-time price, weighted the same way, USD 31.00 against USD 26.00")
        self.assertIn("not what any plant was paid", card["why"])

    def test_wind_flat_output_gives_the_plain_mean_and_a_month_not_held_is_refused(self):
        n = self.ask("What was the wind-weighted real-time price at ERCOT's West hub in July 2019?")["numbers"]
        self.assertAlmostEqual(n["rtm_weighted_usd"], n["rtm_weighted_plain_usd"])
        self.assertIn("held in 240 of the 744 hours of August 2019",
                      self.ask("What was the solar-weighted day-ahead price at ERCOT's West hub in August 2019?").get("refusal") or "")
        self.assertIn("names solar and wind",
                      self.ask("What were the solar- and wind-weighted prices at ERCOT's West hub in July 2019?").get("refusal") or "")

    def test_each_day_is_still_refused_and_no_weight_is_as_before(self):
        self.assertIn('asks for "each day"', self.ask("What was the day-ahead price at ERCOT's West hub each day of July 2019?").get("refusal") or "")
        n = self.ask("What were the mean day-ahead and real-time prices at ERCOT's West hub over July 2019?")["numbers"]
        self.assertNotIn("dam_weighted_usd", n)


if __name__ == "__main__":
    unittest.main()
