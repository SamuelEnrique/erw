"""Chain 910 (session 23113): a CAISO hub's real-time price below zero and its mean (the twelfth thirty's nd01, "Over March to May 2025, how
often was NP15's real-time price below zero in CAISO?", given no answer: the CAISO hub answer reads day-ahead only).

Pinned on a MADE-UP copy of iso_hub_prices_history written here: NP15 from 2019-03-01 to 2019-06-01 (California standard time, UTC-8),
real-time each quarter hour at 20 but -10 in the first two quarter hours of every day's hour from 11:00 (so each such hour holds two below zero
and its mean, 5, is not below zero) and -30 in all four of every day's hour from 12:00; day-ahead each hour at 25 but -5 at 12:00; and a MISO
row that is not read. No warehouse table, no network and no model.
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
    with open(os.path.join(folder, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23113): hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(ent, var, utc, v, market):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": ent, "variable": var, "ts_utc": utc.strftime(Z), "value": str(v), "unit": "USD/MWh", "market": market,
                      "node": ent.split(":")[1], "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        local = dt.datetime(2019, 3, 1)
        while local < dt.datetime(2019, 6, 1, 0, 15):
            utc = local + dt.timedelta(hours=8)
            v = -10.0 if local.hour == 11 and local.minute < 30 else -30.0 if local.hour == 12 else 20.0
            row("caiso:TH_NP15_GEN-APND", "lmp_rtm_15m_mean", utc, v, "caiso_rtm")
            if local.minute == 0:
                row("caiso:TH_NP15_GEN-APND", "lmp_dam", utc, -5.0 if local.hour == 12 else 25.0, "caiso_dam")
            local += dt.timedelta(minutes=15)
        row("miso:INDIANA.HUB", "lmp_rtm_15m_mean", dt.datetime(2019, 4, 1, 8), -99.0, "miso_rtm")


class TheRealTime(unittest.TestCase):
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

    def test_nd01_below_zero_over_months(self):
        card = self.ask("Over March to May 2019, how often was NP15's real-time price below zero in CAISO?")
        self.assertEqual(card.get("id"), "caiso_hub_rt", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["rtm_intervals"], n["rtm_negative_intervals"], n["rtm_hours_any_negative"], n["rtm_hours_mean_negative"],
                          n["dam_hours"], n["dam_hours_negative"]), (8832, 92 * 6, 92 * 2, 92, 2208, 92))
        self.assertTrue(card["subtitle"].startswith("Over March to May 2019, the real-time price at CAISO's NP15 hub was below zero in 552 of its 8,832 "
                                                    "15-minute intervals (6.2%): 184 clock hours held at least one such interval, and in 92 the hour's "
                                                    "mean was below zero; the day-ahead price was below zero in 92 of 2,208 hours"), card["subtitle"])

    def test_the_mean_leads_and_caiso_alone_is_sp15(self):
        card = self.ask("What was the average real-time price at NP15 in April 2019?")
        mean = (20 * 90 - 10 * 2 - 30 * 4) / 96
        self.assertTrue(card["subtitle"].startswith(f"Over April 2019, the real-time price at CAISO's NP15 hub averaged USD {mean:.2f} per MWh"),
                        card["subtitle"])
        self.assertIn("no prices of CAISO's SP15 hub are held", (self.ask("What was CAISO's real-time price in April 2019?")
                                                                          .get("refusal") or ""))

    def test_refused_by_name(self):
        self.assertIn("not over in the table", self.ask("How often was NP15's real-time price below zero in June 2019?").get("refusal") or "")
        self.assertIn("not held whole", self.ask("How often was NP15's real-time price below zero in February 2019?").get("refusal") or "")
        self.assertNotEqual(self.ask("In how many hours of April 2019 was the day-ahead price at CAISO's NP15 hub below zero?").get("id"), "caiso_hub_rt")


if __name__ == "__main__":
    unittest.main()
