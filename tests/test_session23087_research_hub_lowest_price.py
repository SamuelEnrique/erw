"""Session 23087 (chain 910): an ERCOT hub's lowest price over a period and when it fell (the tenth thirty's la05).

"What was the lowest single-hour day-ahead price at ERCOT's South hub in 2025, and when did it fall?" was given no answer: the hub answer
(q_ercot_hub_price) read the highest price and its time (session 23020) and kept "lowest" among the words it avoids. It now reads the lowest
day-ahead hour and the lowest real-time 15-minute interval the same way, says how many hours or intervals share the lowest price when more
than one does (the time given is the earliest), sets hubs or years side by side on it, and refuses the second-lowest by name.

On tables MADE UP here (South hub, 2018 in Central time: day-ahead 30 in every hour but one of -5, real-time 25 in every interval but one of
-40; North hub: day-ahead 10 and real-time 12 throughout) and on test 23046's (North hub 2018: day-ahead 20 and real-time 18 outside the
summer); no table of the warehouse, no network and no model.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23046_research_ercot_hub_summer import write as write_23046  # noqa: E402

LA05 = "What was the lowest single-hour day-ahead price at ERCOT's South hub in 2025, and when did it fall?"
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
Z = "%Y-%m-%dT%H:%M:%SZ"
DIP_DAM = dt.datetime(2018, 3, 10, 9)      # 03:00 Central standard time
DIP_RTM = dt.datetime(2018, 9, 23, 13, 45)      # 08:45 Central daylight time


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): ERCOT hub prices, every value invented\n# Retrieved: 20190105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for node in ("HB_SOUTH", "HB_NORTH"):
            t = dt.datetime(2018, 1, 1, 6)
            while t < dt.datetime(2019, 1, 1, 12):
                dam = (-5.0 if t == DIP_DAM else 30.0) if node == "HB_SOUTH" else 10.0
                out = [("spp_dam", t, dam)]
                for k in range(4):
                    q = t + dt.timedelta(minutes=15 * k)
                    out.append(("spp_rtm", q, (-40.0 if q == DIP_RTM else 25.0) if node == "HB_SOUTH" else 12.0))
                for variable, when, value in out:
                    r = dict.fromkeys(COLS, "")
                    r.update({"entity": "ercot:" + node, "variable": variable, "ts_utc": when.strftime(Z), "value": str(value), "unit": "USD/MWh",
                              "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": node, "source": "made-up",
                              "retrieved_at": "2019-01-05T00:00:00Z"})
                    f.write(",".join(r[c] for c in COLS) + "\n")
                t += dt.timedelta(hours=1)


def ask(folder, question):
    with tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return engine.answer(question, in_dir=folder, out_dir=out, checks=True, log=lambda *a: None)


class ThePick(unittest.TestCase):
    def test_the_lowest_comes_to_the_hub_answer(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            for q in (LA05, "What was the lowest real-time price at ERCOT's North hub in 2024?",
                      "What were the highest and lowest day-ahead prices at ERCOT's West hub in 2025?"):
                self.assertEqual(engine.pick(q)[0].NAME, "ercot_hub_price", q)


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_lowest_and_when(self):
        card = ask(self.tmp.name, LA05.replace("2025", "2018"))
        self.assertEqual(card["id"], "ercot_hub_price")
        self.assertIn("In 2018, the lowest day-ahead price at ERCOT's South hub was USD -5.00 per MWh, in the hour beginning 10 March 2018, 03:00 "
                      "Central; the lowest real-time price was USD -40.00 per MWh, in the 15-minute interval beginning 23 September 2018, 08:45 Central",
                      card["subtitle"])
        self.assertNotIn("the earliest of", card["subtitle"])
        self.assertEqual((card["numbers"]["dam_min_count"], card["numbers"]["rtm_min_count"]), (1, 1))
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_two_hubs_side_by_side_on_the_lowest(self):
        card = ask(self.tmp.name, "What was the lowest day-ahead price at ERCOT's South hub in 2018, against the North hub?")
        self.assertEqual(card["sides"], ["South", "North"])
        self.assertIn("Lowest hourly day-ahead price of 2018: South USD -5.00 per MWh; North USD 10.00 per MWh", card["subtitle"])

    def test_a_rank_below_the_lowest_is_refused_by_name(self):
        card = ask(self.tmp.name, "What was the second-lowest day-ahead price at ERCOT's South hub in 2018?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("second-lowest", card["refusal"])


class Ties(unittest.TestCase):
    def test_a_lowest_shared_by_many_hours_says_so(self):
        with tempfile.TemporaryDirectory() as d:
            write_23046(d)
            card = ask(d, "What was the lowest day-ahead price at ERCOT's North hub in 2018, and when?")
        # outside the summer every hour is 20 and every interval 18: 8,760 less 2,208 summer hours
        self.assertIn("the lowest day-ahead price at ERCOT's North hub was USD 20.00 per MWh, in the hour beginning 1 January 2018, 00:00 Central "
                      "(the earliest of 6,552 hours at that price); the lowest real-time price was USD 18.00 per MWh, in the 15-minute interval "
                      "beginning 1 January 2018, 00:00 Central (the earliest of 26,208 intervals at that price)", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])


if __name__ == "__main__":
    unittest.main()
