"""Chain 910 (session 23110): ERCOT's load zones ranked by their mean price over a year (the twelfth thirty's nf05, "Which ERCOT load zone had
the highest average day-ahead price in 2025?", taken by the hub price answer and refused for the word "load").

Pinned on a MADE-UP copy of ercot_zone_prices_history written here: every hour of ERCOT's operating year 2019 (Central time, from
2019-01-01T06:00Z), day-ahead, LZ_WEST at 40, LZ_HOUSTON at 30 but 60 in its first 876 hours (mean 33), LZ_NORTH at 25, LZ_SOUTH at 20;
LZ_RAYBN at 99 in half the year only, so it is not ranked; and one hour of 2020, so that 2019 is over. A month (at the pick), two years, and a year not
over are refused by name; a hub question stays with the hub answer. No warehouse table, no network and no model.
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

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage,year".split(",")


def write(folder):
    with open(os.path.join(folder, "ercot_zone_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23110): ERCOT load zone prices\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        t0 = dt.datetime(2019, 1, 1, 6)
        for i in range(8761):
            ts = (t0 + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M:%SZ")
            for node, v in (("LZ_WEST", 40.0), ("LZ_HOUSTON", 60.0 if i < 876 else 30.0), ("LZ_NORTH", 25.0), ("LZ_SOUTH", 20.0),
                            ("LZ_RAYBN", 99.0 if i % 2 else None)):
                if v is None:
                    continue
                r = dict.fromkeys(COLS, "")
                r.update({"entity": f"ercot:{node}", "variable": "spp_dam", "ts_utc": ts, "value": str(v), "unit": "USD/MWh", "freq": "PT1H",
                          "market": "ercot_dam", "node": node, "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z", "year": "2019"})
                f.write(",".join(r[c] for c in COLS) + "\n")


class TheZones(unittest.TestCase):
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

    def test_nf05_the_highest_zone(self):
        card = self.ask("Which ERCOT load zone had the highest average day-ahead price in 2019?")
        self.assertEqual(card.get("id"), "ercot_zone_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["zones"], n["high_zone"], n["low_zone"], round(n["high_usd"], 6), round(n["low_usd"], 6)), (4, "LZ_WEST", "LZ_SOUTH", 40.0, 20.0))
        self.assertTrue(card["subtitle"].startswith("Of ERCOT's 4 load zones held for 2019, the mean day-ahead price was highest in West (LZ_WEST), "
                                                    "USD 40.00 per MWh, and lowest in South (LZ_SOUTH), USD 20.00, USD 20.00 apart; not ranked, short "
                                                    "of 99 percent of the year: Rayburn (LZ_RAYBN)"), card["subtitle"])
        self.assertIn("Houston (LZ_HOUSTON) USD 33.00", card["why"])

    def test_the_cheapest_leads_when_asked(self):
        card = self.ask("Which ERCOT load zone was cheapest in 2019, by its mean day-ahead price?")
        self.assertTrue(card["subtitle"].startswith("Of ERCOT's 4 load zones held for 2019, the mean day-ahead price was lowest in South (LZ_SOUTH)"),
                        card["subtitle"])

    def test_refused_by_name_and_the_hub_stays(self):
        for q, why in (("Which ERCOT load zone had the highest day-ahead price in July 2019?", "it names July"),
                       ("Which ERCOT load zone had the highest day-ahead price in 2019 and 2020?", "more than one year"),
                       ("Which ERCOT load zone had the highest day-ahead price in 2020?", "2020 is not over")):
            self.assertIn(why, self.ask(q).get("refusal") or "", q)
        self.assertNotEqual(self.ask("What was the mean day-ahead price at ERCOT's North hub over 2019?").get("id"), "ercot_zone_price")


if __name__ == "__main__":
    unittest.main()
