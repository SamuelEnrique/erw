"""Chain 910 (session 23141): the days of a year on which an ERCOT hub's price swung past a level between the day's highest and lowest
interval (the fourteenth thirty's pa01, "On how many days of 2025 did the real-time price at ERCOT's hub average swing more than $200/MWh
between the day's highest and lowest 15-minute interval?", given the days with an interval above $200).

Pinned on a MADE-UP ercot_all_hub_prices_history written here, ERCOT's West hub over 2019, days on Central prevailing time: day-ahead 30
in every hour, but on 15 March 10 in the first twelve hours and 260 in the rest (a swing of 250), and 100 in the first hour of 2 June (70);
real-time 31 in every interval, but 250 in the first interval of 3 March (219), 500 in the first of 20 July (469), and on 10 August four
intervals not held and 900 in another (a day under 99 percent: not counted, not the widest). No warehouse table, no network, no model.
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
        return 10.0 if local.hour < 12 else 260.0
    if (local.month, local.day, local.hour) == (6, 2, 0):
        return 100.0
    return 30.0


def rtm(local):
    first = local.hour == 0 and local.minute == 0
    if first and (local.month, local.day) == (3, 3):
        return 250.0
    if first and (local.month, local.day) == (7, 20):
        return 500.0
    if first and (local.month, local.day) == (8, 10):
        return 900.0
    return 31.0


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23141): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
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
                if (lq.month, lq.day) == (8, 10) and lq.hour == 12 and dropped < 4:
                    dropped += 1
                    continue
                row("spp_rtm", q, rtm(lq))
            t += dt.timedelta(hours=1)


class DaySwing(unittest.TestCase):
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

    def test_pa01_wording_real_time_leads(self):
        card = self.ask("On how many days of 2019 did the real-time price at ERCOT's West hub swing more than $200/MWh between the day's "
                        "highest and lowest 15-minute interval?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["rtm_swing_days_held"], n["rtm_swing_days_past"], n["rtm_swing_widest_day"]), (364, 2, "2019-07-20"))
        self.assertAlmostEqual(n["rtm_swing_widest_usd"], 469.0)
        self.assertEqual((n["dam_swing_days_held"], n["dam_swing_days_past"], n["dam_swing_widest_day"]), (365, 1, "2019-03-15"))
        self.assertEqual(card["subtitle"],
                         "In 2019, the real-time price at ERCOT's West hub swung more than USD 200 per MWh between the day's highest and lowest "
                         "15-minute interval on 2 of the 364 days held (widest 20 July, USD 469.00; USD 1.89 on an average day); the day-ahead "
                         "price, between its highest and lowest hour, on 1 day (widest 15 March, USD 250.00)")
        self.assertTrue(card["why"].startswith("A day's swing is its highest price less its lowest"), card["why"])
        self.assertNotIn("holds at least one price past the level", card["why"])

    def test_day_ahead_leads_when_asked(self):
        card = self.ask("On how many days of 2019 did the day-ahead price at ERCOT's West hub swing more than $60/MWh within the day?")
        self.assertTrue(card["subtitle"].startswith(
            "In 2019, the day-ahead price at ERCOT's West hub swung more than USD 60 per MWh between the day's highest and lowest hour on 2 "
            "of the 365 days held (widest 15 March, USD 250.00"), card["subtitle"])
        self.assertEqual(card["numbers"]["rtm_swing_days_past"], 2)

    def test_a_swing_with_no_level_is_refused_by_name(self):
        self.assertIn("names no swing in USD per MWh",
                      self.ask("On how many days of 2019 did the real-time price at ERCOT's West hub swing within the day?").get("refusal") or "")

    def test_a_price_past_a_level_is_as_before(self):
        n = self.ask("On how many days of 2019 did the real-time price at ERCOT's West hub go above $200/MWh in at least one "
                     "15-minute interval?")["numbers"]
        self.assertNotIn("rtm_swing_days_held", n)


if __name__ == "__main__":
    unittest.main()
