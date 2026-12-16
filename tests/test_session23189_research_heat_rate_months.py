"""Chain 910 (session 23189): the months of a year ranked by an ERCOT hub's implied heat rate (the sixteenth thirty's re03, "In which month of
2025 was the implied heat rate at ERCOT's North hub highest, using Henry Hub gas?", taken by the spot price answer: "which month" was in this
answer's AVOID).

Pinned on MADE-UP copies of ercot_all_hub_prices_history and eia_fuel_spot_prices written here: ERCOT's North hub every hour of 2019 (Central
prevailing time) at 10 USD per MWh times the month's number, and Henry Hub at 2.00 every day of 2019, so each month's implied heat rate is 5
times its number: January 5, December 60. No warehouse table, no network and no model.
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


def write(folder):
    ct = ZoneInfo("America/Chicago")

    def out(f, ent, var, ts, v):
        r = dict.fromkeys(COLS, "")
        r.update({"entity": ent, "variable": var, "ts_utc": ts, "value": str(v), "source": "made-up", "retrieved_at": "2026-12-16T01:00:00Z"})
        f.write(",".join(r[c] for c in COLS) + "\n")
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23189): ERCOT hub prices, every value invented\n" + ",".join(COLS) + "\n")
        t = dt.datetime(2019, 1, 1, 6, tzinfo=dt.timezone.utc)
        while t < dt.datetime(2020, 1, 1, 6, tzinfo=dt.timezone.utc):
            out(f, "ercot:HB_NORTH", "spp_dam", t.strftime("%Y-%m-%dT%H:%M:%SZ"), 10.0 * t.astimezone(ct).month)
            t += dt.timedelta(hours=1)
    with open(os.path.join(folder, "eia_fuel_spot_prices.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23189): Henry Hub spot prices, every value invented\n" + ",".join(COLS) + "\n")
        d = dt.date(2019, 1, 1)
        while d <= dt.date(2019, 12, 31):
            out(f, "eia:henry_hub", "spot_price", d.isoformat() + "T00:00:00Z", 2.0)
            d += dt.timedelta(days=1)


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

    def test_re03_wording(self):
        card = self.ask("In which month of 2019 was the implied heat rate at ERCOT's North hub highest, using Henry Hub gas?")
        self.assertEqual(card.get("id"), "implied_heat_rate", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["months"], n["month_high"], n["month_high_heat_rate"], n["month_high_days"], n["month_low"], n["month_low_heat_rate"]),
                         (12, "2019-12", 60.0, 31, "2019-01", 5.0))
        self.assertTrue(card["subtitle"].startswith("In 2019, ERCOT's North hub's implied heat rate against Henry Hub gas was highest in December 2019, "
                                                    "60.00 MMBtu per MWh (the mean of its 31 daily values), and lowest in January 2019, 5.00"), card["subtitle"])
        self.assertIn("Feb 10.00", card["why"])

    def test_the_lowest_leads_when_asked(self):
        sub = self.ask("Which month of 2019 had the lowest implied heat rate at ERCOT's North hub against Henry Hub?")["subtitle"]
        self.assertTrue(sub.startswith("In 2019, ERCOT's North hub's implied heat rate against Henry Hub gas was lowest in January 2019, 5.00"), sub)

    def test_a_span_of_months_is_not_ranked(self):
        self.assertIn("ranks the months of a calendar year",
                      self.ask("In which month from March to May 2019 was the implied heat rate at ERCOT's North hub highest?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
