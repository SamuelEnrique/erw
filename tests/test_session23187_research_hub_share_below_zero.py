"""Chain 910 (session 23187): the share of an ERCOT hub's real-time intervals and day-ahead hours below zero (the sixteenth thirty's re01, "In
2025, what share of the 15-minute real-time intervals at ERCOT's West hub settled below zero?", taken by no answer: it named no word of the
price group).

Pinned on a MADE-UP ercot_all_hub_prices_history written here: the West hub over 2019 in Central prevailing time, every hour, and the first day of 2020 (so the year reads as over). Day-ahead USD -5
in the hours beginning 3 and 4 a.m. Central and 30 in every other, so 730 of 8,760 hours below zero (8.33%); real-time 30 in every
15-minute interval but the first of the hour beginning 2 a.m., at -1, which the spring day lacks, so 364 of 35,040 intervals (1.04%). No
warehouse table, no network, no model.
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

YEAR = 2019
COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url", "retrieved_at", "vintage", "year"]
RE01 = f"In {YEAR}, what share of the 15-minute real-time intervals at ERCOT's West hub settled below zero?"


def write_table(folder):
    ct = ZoneInfo("America/Chicago")
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in ("Energy Research Warehouse (ERW): ercot_all_hub_prices_history (a made-up copy for a test)", "Shape: series (docs/datastandard.md v0).",
                     "Retrieved: 20261216T010000Z (UTC) by a test", "Source: erw:ercot_all_hub_prices_history (made up)"):
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")

        def row(t, var, market, value):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": "ercot:HB_WEST", "variable": var, "ts_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "value": str(float(value)), "unit": "USD/MWh",
                      "market": market, "node": "HB_WEST", "source": "made-up", "retrieved_at": "2020-02-02T02:02:02Z", "year": str(t.astimezone(ct).year)})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")

        t, end = dt.datetime(YEAR, 1, 1, 6, tzinfo=dt.timezone.utc), dt.datetime(YEAR + 1, 1, 2, 6, tzinfo=dt.timezone.utc)
        while t < end:
            local = t.astimezone(ct)
            if local.minute == 0:
                row(t, "spp_dam", "ercot_dam", -5 if local.hour in (3, 4) else 30)
            row(t, "spp_rtm", "ercot_rtm", -1 if (local.hour == 2 and local.minute == 0) else 30)
            t += dt.timedelta(minutes=15)


class ShareBelowZero(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_pick(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            self.assertEqual(getattr(engine.pick(RE01)[0], "NAME", None), "ercot_hub_price")

    def test_re01_wording(self):
        card = self.ask(RE01)
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["rtm_negative_intervals"], n["rtm_intervals"], n["rtm_negative_share_pct"], n["dam_hours_negative"], n["dam_hours"],
                          n["dam_negative_share_pct"]), (364, 35040, round(100 * 364 / 35040, 4), 730, 8760, round(100 * 730 / 8760, 4)))
        self.assertTrue(card["subtitle"].startswith(f"In {YEAR}, 1.04% of the real-time 15-minute intervals at ERCOT's West hub settled below zero, "
                                                    "364 of 35,040: "), card["subtitle"])
        self.assertTrue(card["subtitle"].endswith("the day-ahead price was below zero in 8.33% of its hours, 730 of 8,760"), card["subtitle"])

    def test_day_ahead_share_leads_when_asked_alone(self):
        sub = self.ask(f"What percent of hours did ERCOT's West hub day-ahead price go below zero in {YEAR}?")["subtitle"]
        self.assertTrue(sub.startswith(f"In {YEAR}, the day-ahead price at ERCOT's West hub was below zero in 8.33% of its hours, 730 of 8,760; "), sub)

    def test_a_count_keeps_its_sentence(self):
        sub = self.ask(f"How many real-time intervals at ERCOT's West hub were negative in {YEAR}?")["subtitle"]
        self.assertTrue(sub.startswith(f"In {YEAR}, the real-time price at ERCOT's West hub was below zero in 364 of its 35,040"), sub)


if __name__ == "__main__":
    unittest.main()
