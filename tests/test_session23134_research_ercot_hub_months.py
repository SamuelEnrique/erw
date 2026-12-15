"""Chain 910 (session 23134): an ERCOT hub's months ranked, by the swing between their highest and lowest daily mean or by their mean (the
thirteenth thirty's oa04, "In which month of 2025 did the Houston hub's daily average real-time price swing most between its highest and
lowest day?", given no answer: "which month" was the answer's AVOID, and "daily" its refusal).

Pinned on a MADE-UP ercot_all_hub_prices_history written here, ERCOT's West hub over 2019, days on Central prevailing time (the two days
the clock changes hold 23 and 25 hours): day-ahead 10 times the month's number in every hour, but 200 in every hour of 15 March and 0 in
every hour of 2 June; real-time 10 times the month's number plus 1 in every interval, but 300 in every interval of 20 July, and four
intervals of 10 August not held (a day under 99 percent, so August is not ranked in real time). No warehouse table, no network, no model.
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


def dam(local):
    if (local.month, local.day) == (3, 15):
        return 200.0
    if (local.month, local.day) == (6, 2):
        return 0.0
    return 10.0 * local.month


def rtm(local):
    return 300.0 if (local.month, local.day) == (7, 20) else 10.0 * local.month + 1


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23134): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(variable, ts, v):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_WEST", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_WEST", "source": "made-up",
                      "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        t = dt.datetime(2019, 1, 1, 6, tzinfo=dt.timezone.utc)
        dropped = 0
        while t < dt.datetime(2020, 1, 2, 6, tzinfo=dt.timezone.utc):      # a day past the year, so that 2019 is over in the table
            row("spp_dam", t, dam(t.astimezone(TZ)))
            for k in range(4):
                q = t + dt.timedelta(minutes=15 * k)
                lq = q.astimezone(TZ)
                if (lq.month, lq.day) == (8, 10) and dropped < 4:
                    dropped += 1
                    continue
                row("spp_rtm", q, rtm(lq))
            t += dt.timedelta(hours=1)


class Months(unittest.TestCase):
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

    def test_oa04_wording(self):
        card = self.ask("In which month of 2019 did the West hub's daily average real-time price at ERCOT swing most between its highest and "
                        "lowest day?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["rtm_months_ranked"], n["dam_months_ranked"]), (11, 12))
        self.assertTrue(card["subtitle"].startswith(
            "In 2019, the month in which the daily mean real-time price at ERCOT's West hub swung most between its highest and lowest day was July "
            "2019: from USD 71.00 per MWh on 1 July to USD 300.00 on 20 July, USD 229.00 apart (11 months ranked); the day-ahead price's widest "
            "month was March 2019, USD 170.00 apart. "), card["subtitle"])

    def test_narrowest_and_a_tie_goes_to_the_earlier_month(self):
        n = self.ask("Which month of 2019 had the narrowest swing of daily day-ahead prices at ERCOT's West hub?")["numbers"]
        self.assertEqual((n["dam_swing_narrowest_month"], n["dam_swing_narrowest_usd"]), ("2019-01", 0))
        self.assertEqual((n["dam_swing_widest_month"], n["dam_swing_widest_low_day"], n["dam_swing_widest_high_day"]),
                         ("2019-03", "2019-03-01", "2019-03-15"))

    def test_month_means(self):
        card = self.ask("Which month of 2019 had the lowest average day-ahead price at ERCOT's West hub?")
        self.assertTrue(card["subtitle"].startswith("In 2019, the month with the lowest mean day-ahead price at ERCOT's West hub was January 2019, "
                                                    "USD 10.00 per MWh, and the highest December 2019, USD 120.00 (12 months ranked)"), card["subtitle"])
        self.assertAlmostEqual(card["numbers"]["rtm_month_mean_max_usd"], 121.0)

    def test_which_month_with_no_year_is_refused_by_name(self):
        self.assertIn("asks which month and names no year",
                      self.ask("Which month had the highest real-time price at ERCOT's West hub?").get("refusal") or "")

    def test_a_question_with_no_month_asked_is_as_before(self):
        n = self.ask("What was the mean day-ahead and real-time price at ERCOT's West hub over 2019, and the gap between them?")["numbers"]
        self.assertNotIn("dam_months_ranked", n)


if __name__ == "__main__":
    unittest.main()
