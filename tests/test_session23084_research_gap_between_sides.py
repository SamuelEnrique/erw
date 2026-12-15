"""Session 23084 (chain 910): the gap between two sides named next to each other (the tenth thirty's ld05).

"How wide was the gap between the average day-ahead prices at ERCOT's Houston and West hubs in 2025?" was refused as naming more than one
hub. Two sides of an answer named next to each other after "the gap between" (or difference, spread) are now set against each other
(engine._sides_between): each is asked as "What was the ..." with that one side, the words of the gap left out so that the hub answer does
not read its own gap (the day-ahead mean less the real-time mean), and the card gives the larger less the smaller.

On a table MADE UP here (ERCOT's Houston hub: day-ahead 40, real-time 38 in every hour of 2018 in Central time; West 30 and 31; North 25
and 24); no table of the warehouse, no network and no model.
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
import q_ercot_hub_price as hub  # noqa: E402

LD05 = "How wide was the gap between the average day-ahead prices at ERCOT's Houston and West hubs in 2025?"
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
Z = "%Y-%m-%dT%H:%M:%SZ"
PRICES = {"HB_HOUSTON": (40.0, 38.0), "HB_WEST": (30.0, 31.0), "HB_NORTH": (25.0, 24.0)}


def write(folder):
    """2018 in Central time is 1 January 2018 06:00Z to 1 January 2019 06:00Z; six hours after it are held, so the year is over."""
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): ERCOT hub prices, every value invented\n# Retrieved: 20190105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for node, (dam, rtm) in PRICES.items():
            t = dt.datetime(2018, 1, 1, 6)
            while t < dt.datetime(2019, 1, 1, 12):
                for variable, when, value in [("spp_dam", t, dam)] + [("spp_rtm", t + dt.timedelta(minutes=15 * k), rtm) for k in range(4)]:
                    r = dict.fromkeys(COLS, "")
                    r.update({"entity": "ercot:" + node, "variable": variable, "ts_utc": when.strftime(Z), "value": str(value), "unit": "USD/MWh",
                              "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": node, "source": "made-up",
                              "retrieved_at": "2019-01-05T00:00:00Z"})
                    f.write(",".join(r[c] for c in COLS) + "\n")
                t += dt.timedelta(hours=1)


class TheSides(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def test_two_hubs_next_to_each_other(self):
        got = engine.sides_named(LD05, hub)
        self.assertEqual(got, [("Houston", "What was the average day-ahead prices at ERCOT's Houston hubs in 2025?"),
                               ("West", "What was the average day-ahead prices at ERCOT's West hubs in 2025?")])
        got = engine.sides_named("What was the spread between the average day-ahead prices at ERCOT's North hub and its West hub in 2025?", hub)
        self.assertEqual([s for s, _ in got], ["North", "West"])

    def test_what_is_not_two_sides_next_to_each_other(self):
        for q in ("What was the gap between day-ahead and real-time prices at ERCOT's North hub in 2025?",      # one hub: its own gap
                  "What was the gap between the day-ahead prices at ERCOT's Houston, North and West hubs in 2025?",      # three
                  "What was the difference between the Houston hub in 2025 and the West hub?",      # a year between the two
                  "What were the average day-ahead prices at ERCOT's Houston and West hubs in 2025?"):      # no gap asked
            self.assertIsNone(engine.sides_named(q, hub), q)


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_gap_between_two_hubs(self):
        card = self.ask(LD05.replace("2025", "2018"))
        self.assertEqual(card["id"], "ercot_hub_price")
        self.assertEqual(card["sides"], ["Houston", "West"])
        self.assertIn("Mean day-ahead price over 2018: Houston USD 40.00 per MWh; West USD 30.00 per MWh. The larger less the smaller: "
                      "USD 10.00 per MWh (Houston the larger)", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_one_hub_still_reads_its_own_gap(self):
        card = self.ask("What was the gap between day-ahead and real-time prices at ERCOT's North hub in 2018?")
        self.assertEqual(card["id"], "ercot_hub_price")
        self.assertIn("so day-ahead ran USD 1.00 above real-time", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
