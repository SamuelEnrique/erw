"""Chain 910 (session 23160): the hours a CAISO hub's real-time price was above (or below) its day-ahead price for the same hour (the fifteenth
thirty's qe02, "In 2025, in how many hours did SP15's real-time price settle above its day-ahead price for the same hour?", given the year's
means and the intervals below zero).

Pinned on a MADE-UP copy of iso_hub_prices_history written here: SP15 over April 2019 (30 days, California standard time, UTC-8), day-ahead
each hour at 25 but -5 at 12:00; real time each quarter hour at 30 in the hours from 00:00 to 05:00 (above day-ahead), 25 at 07:00 (equal),
-30 at 12:00 (below -5) and 20 otherwise (below 25). Each day: 6 hours above, 1 equal, 17 below; the mean gap, real time less day-ahead,
(6 x 5 + 0 - 25 - 16 x 5) / 24 = -3.125. No warehouse table, no network and no model.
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


def rt_value(hour):
    return 30.0 if hour <= 5 else 25.0 if hour == 7 else -30.0 if hour == 12 else 20.0


def write(folder):
    with open(os.path.join(folder, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23160): hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(var, utc, v, market):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "caiso:TH_SP15_GEN-APND", "variable": var, "ts_utc": utc.strftime(Z), "value": str(v), "unit": "USD/MWh",
                      "market": market, "node": "TH_SP15_GEN-APND", "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        local = dt.datetime(2019, 4, 1)
        while local < dt.datetime(2019, 5, 1, 0, 15):
            utc = local + dt.timedelta(hours=8)
            row("lmp_rtm_15m_mean", utc, rt_value(local.hour), "caiso_rtm")
            if local.minute == 0:
                row("lmp_dam", utc, -5.0 if local.hour == 12 else 25.0, "caiso_dam")
            local += dt.timedelta(minutes=15)


class AgainstDayAhead(unittest.TestCase):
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

    def test_qe02_wording(self):
        card = self.ask("In April 2019, in how many hours did SP15's real-time price settle above its day-ahead price for the same hour?")
        self.assertEqual(card.get("id"), "caiso_hub_rt", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["paired_hours"], n["unpaired_hours"], n["rt_above_da_hours"], n["rt_below_da_hours"], n["rt_equal_da_hours"],
                          n["rt_above_da_intervals"], n["paired_intervals"]), (720, 0, 180, 510, 30, 720, 2880))
        self.assertAlmostEqual(n["rt_less_da_mean_usd"], -3.125, places=6)
        self.assertTrue(card["subtitle"].startswith("Over April 2019, the real-time price at CAISO's SP15 hub was above its day-ahead price for the "
                                                    "same hour in 180 of 720 hours, and below it in 510 (equal in 30); on average real time ran "
                                                    "USD 3.12 per MWh below day-ahead"), card["subtitle"])

    def test_below_leads_when_asked(self):
        card = self.ask("In April 2019, in how many hours was SP15's real-time price below its day-ahead price?")
        self.assertIn("was below its day-ahead price for the same hour in 510 of 720 hours, and above it in 180", card["subtitle"])

    def test_a_margin_is_refused_and_the_plain_card_stands(self):
        self.assertIn("by a margin in dollars", self.ask("In April 2019, in how many hours was SP15's real-time price more than $10 above its "
                                                         "day-ahead price?").get("refusal") or "")
        n = self.ask("In April 2019, what did SP15's real-time price average?")["numbers"]
        self.assertNotIn("paired_hours", n)


if __name__ == "__main__":
    unittest.main()
