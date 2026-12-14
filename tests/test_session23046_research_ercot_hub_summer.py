"""Chain 910 (session 23046): the ERCOT hub price answer reads the summer of a year, as the CAISO hub answer does since
session 23039.

"What was the average day-ahead price at ERCOT's North hub in the summer of 2025?" was refused where the engine holds the seasons
as conditions, and given the whole year where it does not. The answer now reads the summer of a year named as June, July and
August of that year in Central prevailing time, says so on the card, and is asked once a year when two summers are set side by
side. Pinned here on a MADE-UP table written into a temporary folder (every price invented): the means and counts of a summer
worked out by hand; two summers side by side; a summer held under 99 percent refused with the counts; a summer with no year,
"last summer", a summer with a month and a winter refused by name; a whole year and a month asked with no summer read as before.
No warehouse table, no network and no model is used: RESEARCH_GENERAL is set to off for each test and put back after it.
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

READ = "2020-01-05T00:00:00Z"
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
SUMMER_HOURS = 92 * 24      # June, July and August
Z = "%Y-%m-%dT%H:%M:%SZ"


def summer(t):
    """Central daylight time through the whole season: 1 June 00:00 local is 05:00Z, 1 September 00:00 local is 05:00Z."""
    return dt.datetime(t.year, 6, 1, 5) <= t < dt.datetime(t.year, 9, 1, 5)


def rows():
    """MADE UP, ERCOT's North hub. 2018, the whole year (from 1 January 06:00Z, midnight Central standard time): day-ahead 20 and
    real-time 18 outside the summer; in the summer day-ahead 50 and real-time 40, but the interval beginning 15 July 21:00Z is 300.
    2019, 1 June 05:00Z to 3 September 05:00Z: day-ahead 80, real-time 70. 2017, the summer: day-ahead 10, real-time 9, and the first
    60 day-ahead hours of July are left out."""
    out = []
    t = dt.datetime(2018, 1, 1, 6)
    while t < dt.datetime(2019, 1, 1, 6):
        s = summer(t)
        out.append(("spp_dam", t, 50.0 if s else 20.0))
        for k in range(4):
            q = t + dt.timedelta(minutes=15 * k)
            out.append(("spp_rtm", q, 300.0 if q == dt.datetime(2018, 7, 15, 21) else 40.0 if s else 18.0))
        t += dt.timedelta(hours=1)
    t = dt.datetime(2019, 6, 1, 5)
    while t < dt.datetime(2019, 9, 3, 5):
        out.append(("spp_dam", t, 80.0))
        out += [("spp_rtm", t + dt.timedelta(minutes=15 * k), 70.0) for k in range(4)]
        t += dt.timedelta(hours=1)
    t = dt.datetime(2017, 6, 1, 5)
    while t < dt.datetime(2017, 9, 1, 5):
        if not (dt.datetime(2017, 7, 1, 5) <= t < dt.datetime(2017, 7, 1, 5) + dt.timedelta(hours=60)):
            out.append(("spp_dam", t, 10.0))
        out += [("spp_rtm", t + dt.timedelta(minutes=15 * k), 9.0) for k in range(4)]
        t += dt.timedelta(hours=1)
    return out


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): ERCOT hub prices, every value invented\n# Retrieved: 20200105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for variable, t, value in rows():
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_NORTH", "variable": variable, "ts_utc": t.strftime(Z), "value": str(value), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_NORTH", "source": "made-up",
                      "retrieved_at": READ})
            f.write(",".join(r[c] for c in COLS) + "\n")


def quiet(*_):
    return None


class General(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=quiet)


class ASummer(General):
    def test_the_summer_of_a_year_is_june_july_and_august_and_the_card_says_so(self):
        card = self.ask("What was the average day-ahead price at ERCOT's North hub in the summer of 2018?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["dam_hours"], n["rtm_intervals"]), (SUMMER_HOURS, SUMMER_HOURS * 4))
        self.assertAlmostEqual(n["dam_mean_usd"], 50.0, places=4)
        # by hand: one interval at 300, the other 8,831 at 40
        self.assertAlmostEqual(n["rtm_mean_usd"], (300.0 + (SUMMER_HOURS * 4 - 1) * 40.0) / (SUMMER_HOURS * 4), places=3)
        self.assertEqual(n["rtm_max_usd"], 300.0)
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertIn("over the summer of 2018 (June, July and August)", card["subtitle"])
        self.assertIn("read as June, July and August", card["why"])

    def test_two_summers_are_set_side_by_side(self):
        card = self.ask("What was the average day-ahead price at ERCOT's North hub in the summer of 2019, against the summer of 2018?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["y2019_dam_hours"], n["y2018_dam_hours"]), (SUMMER_HOURS, SUMMER_HOURS))
        self.assertAlmostEqual(n["y2019_dam_mean_usd"], 80.0, places=4)
        self.assertAlmostEqual(n["sides_apart"], 30.0, places=3)
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_a_count_above_a_price_is_of_the_summers_own_intervals(self):
        card = self.ask("In how many hours of the summer of 2018 was the real-time price at ERCOT's North hub above USD 100 per MWh?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["rtm_intervals"], n["rtm_intervals_above"], n["rtm_hours_any_above"]), (SUMMER_HOURS * 4, 1, 1))
        self.assertIn("In the summer of 2018 (June, July and August)", card["subtitle"])

    def test_a_whole_year_and_a_month_asked_with_no_summer_are_read_as_before(self):
        card = self.ask("What was the average day-ahead price at ERCOT's North hub in 2018?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        self.assertEqual(card["numbers"]["dam_hours"], 8760)
        self.assertAlmostEqual(card["numbers"]["dam_mean_usd"], (SUMMER_HOURS * 50.0 + (8760 - SUMMER_HOURS) * 20.0) / 8760, places=3)
        self.assertNotIn("summer", card["subtitle"])
        card = self.ask("What was the average day-ahead price at ERCOT's North hub in July 2018?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        self.assertEqual(card["numbers"]["dam_hours"], 31 * 24)
        self.assertNotIn("summer", card["subtitle"])


class Refused(General):
    def refusal(self, question):
        card = self.ask(question)
        self.assertEqual(card["id"], "research_refusal", (question, card.get("subtitle")))
        return card["refusal"]

    def test_a_summer_held_under_99_percent_is_refused_with_the_counts(self):
        said = self.refusal("What was the average day-ahead price at ERCOT's North hub in the summer of 2017?")
        self.assertIn("2,148 day-ahead hours and 8,832 real-time intervals of the 2,208 hours of June, July and August 2017", said)

    def test_a_summer_not_in_the_table_is_refused_with_the_counts(self):
        self.assertIn("0 day-ahead hours and 0 real-time intervals of the 2,208 hours",
                      self.refusal("What was the average day-ahead price at ERCOT's North hub in the summer of 2016?"))

    def test_a_summer_with_no_year_last_summer_and_a_summer_with_a_month_are_refused_by_name(self):
        self.assertIn("a summer and no year", self.refusal("What was the average day-ahead price at ERCOT's North hub in the summer?"))
        self.assertIn("a summer this answer does not read", self.refusal("What was the average real-time price at ERCOT's North hub last summer?"))
        with self.assertRaises(hub.NoData) as e:
            hub.compute(self.tmp.name, "What was the average day-ahead price at ERCOT's North hub in July 2018, the middle of the summer?")
        self.assertIn("a summer and a month", str(e.exception))

    def test_a_winter_is_refused_by_name(self):
        # by the engine's list of conditions where it holds the seasons, else by the answer itself: a winter straddles two years
        self.assertIn("winter", self.refusal("What was the average day-ahead price at ERCOT's North hub in the winter of 2018?"))
        with self.assertRaises(hub.NoData) as e:
            hub.summer_asked("What was the average day-ahead price at ERCOT's North hub in the winter of 2018?")
        self.assertIn("a season this answer does not read (winter)", str(e.exception))


if __name__ == "__main__":
    unittest.main()
