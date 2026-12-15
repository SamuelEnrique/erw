"""Chain 910 (session 23125): an ERCOT hub's price over a quarter, a half or a span of months, and one quarter against another (the
thirteenth thirty's oe03, "How did the Houston hub's average day-ahead price in the third quarter of 2025 compare with the third quarter of
2024?", given no answer).

Pinned on a MADE-UP copy of ercot_all_hub_prices_history written here: ERCOT's Houston hub over the first quarter of 2018 and of 2019 and
the first day of April of each (Central prevailing time), day-ahead 10 in January, 20 in February and 30 in March of 2019 and 5 in every
hour of 2018, real-time 1 below the day-ahead in every interval. Neither year is whole in the table, so each month of a span is read alone.
No warehouse table, no network and no model.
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
CT = ZoneInfo("America/Chicago")
UTC = dt.timezone.utc


def dam(local):
    return 5.0 if local.year == 2018 else {1: 10.0, 2: 20.0, 3: 30.0}.get(local.month, 40.0)


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23125): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(variable, ts, v):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_HOUSTON", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_HOUSTON", "source": "made-up",
                      "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        for year in (2018, 2019):
            t = dt.datetime(year, 1, 1, tzinfo=CT).astimezone(UTC)
            end = dt.datetime(year, 4, 2, tzinfo=CT).astimezone(UTC)
            while t < end:
                local = t.astimezone(CT)
                row("spp_dam", t, dam(local))
                for k in range(4):
                    row("spp_rtm", t + dt.timedelta(minutes=15 * k), dam(local) - 1.0)
                t += dt.timedelta(hours=1)


HOURS_2019 = {1: 744, 2: 672, 3: 743}      # March 2019 loses an hour to daylight time


class Quarters(unittest.TestCase):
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

    def test_a_quarter(self):
        card = self.ask("What was the average day-ahead price at the Houston hub in the first quarter of 2019?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        mean = (10 * 744 + 20 * 672 + 30 * 743) / 2159
        self.assertEqual((n["dam_hours"], n["rtm_intervals"]), (2159, 2159 * 4))
        self.assertAlmostEqual(n["dam_mean_usd"], mean)
        self.assertTrue(card["subtitle"].startswith(f"The day-ahead price at ERCOT's Houston hub averaged USD {mean:.2f} per MWh over the first "
                                                    "quarter of 2019"), card["subtitle"])

    def test_a_span_of_months(self):
        n = self.ask("What was the mean day-ahead price at ERCOT's Houston hub over February to March 2019?")["numbers"]
        self.assertAlmostEqual(n["dam_mean_usd"], (20 * 672 + 30 * 743) / (672 + 743))

    def test_oe03_one_quarter_against_another(self):
        card = self.ask("How did the Houston hub's average day-ahead price in the first quarter of 2019 compare with the first quarter of 2018?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertIn("averaged USD 20.00 per MWh over the first quarter of 2019", card["subtitle"])
        self.assertIn("averaged USD 5.00 per MWh over the first quarter of 2018", card["subtitle"])

    def test_a_quarter_not_held_is_refused_by_name(self):
        card = self.ask("What was the average day-ahead price at the Houston hub in the second quarter of 2019?")
        self.assertEqual(card.get("id"), "research_refusal")
        self.assertIn("2019", card["refusal"])


if __name__ == "__main__":
    unittest.main()
