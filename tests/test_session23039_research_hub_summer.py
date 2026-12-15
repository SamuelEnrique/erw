"""Chain 910 (session 23039): the CAISO hub price answer reads the summer of a year (the fifth thirty's gb04).

"What was the average day-ahead price at SP15 in the summer of 2025, against the summer of 2024?" was refused: a summer is a
condition, and the answer read whole years. It now reads the summer of a year named as June, July and August of that year in
California's local standard time, says so on the card, and is asked once a year when two summers are set side by side.
Pinned here on a MADE-UP table written into a temporary folder (every price invented): the mean, the hours and the hours
below zero of a summer worked out by hand; two summers side by side; a summer held under 99 percent refused with the count;
a summer with no year, "last summer" and a winter refused by name; and a whole year asked with no summer in the question
read as before. No warehouse table, no network and no model is used: RESEARCH_GENERAL is set to off for each test and put
back after it.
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
import q_hub_price_year as hub  # noqa: E402

READ = "2020-01-05T00:00:00Z"
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
SUMMER_HOURS = 92 * 24      # June, July and August


def local_hours(year, lacking=0):
    """Every hour of a made-up year at SP15 in local standard time (UTC-8), as (local hour, UTC text), the first `lacking` hours of July left out."""
    out, t, end = [], dt.datetime(year, 1, 1), dt.datetime(year + 1, 1, 1)
    july = dt.datetime(year, 7, 1)
    while t < end:
        if not (july <= t < july + dt.timedelta(hours=lacking)):
            out.append((t, (t + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:00:00Z")))
        t += dt.timedelta(hours=1)
    return out


def price(year, local):
    """MADE UP. 2018: 20 outside the summer; in the summer 50, but -5 in the hour beginning 12:00 of every day (92 hours) and 0 in the
    hour beginning 13:00 of 1 June. 2019: 30 outside the summer, 80 in every summer hour. 2017 (July lacks hours): 10."""
    summer = local.month in (6, 7, 8)
    if year == 2018:
        if not summer:
            return 20.0
        if local.hour == 12:
            return -5.0
        if (local.month, local.day, local.hour) == (6, 1, 13):
            return 0.0
        return 50.0
    if year == 2019:
        return 80.0 if summer else 30.0
    return 10.0


def write(folder):
    with open(os.path.join(folder, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): hub prices, every value invented\n# Retrieved: 20200105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for year, lacking in ((2017, 60), (2018, 0), (2019, 0)):
            for local, utc in local_hours(year, lacking):
                r = dict.fromkeys(COLS, "")
                r.update({"entity": "caiso:TH_SP15_GEN-APND", "variable": "lmp_dam", "ts_utc": utc, "value": str(price(year, local)), "unit": "USD/MWh",
                          "freq": "PT1H", "market": "caiso_dam", "node": "TH_SP15_GEN-APND", "source": "made-up", "retrieved_at": READ})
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
        card = self.ask("What was the average day-ahead price at SP15 in the summer of 2018?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual(n["hours"], SUMMER_HOURS)
        self.assertEqual(n["negative_hours"], 92)
        self.assertEqual(n["zero_or_below_hours"], 93)
        # by hand: 92 hours at -5, one at 0, the other 2,115 at 50
        self.assertAlmostEqual(n["mean_usd"], round((92 * -5.0 + 0.0 + (SUMMER_HOURS - 93) * 50.0) / SUMMER_HOURS, 4), places=4)
        self.assertEqual((n["max_usd"], n["min_usd"]), (50.0, -5.0))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertIn("In the summer of 2018 (June, July and August), the day-ahead price at CAISO's SP15 hub", card["subtitle"])
        self.assertIn("read as June, July and August", card["why"])
        self.assertIn("all 2,208 hours", card["subtitle"])

    def test_two_summers_are_set_side_by_side_on_the_mean(self):
        card = self.ask("What was the average day-ahead price at SP15 in the summer of 2019, against the summer of 2018?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["y2019_hours"], n["y2018_hours"]), (SUMMER_HOURS, SUMMER_HOURS))
        self.assertAlmostEqual(n["y2019_mean_usd"], 80.0, places=4)
        self.assertAlmostEqual(n["sides_apart"], 80.0 - n["y2018_mean_usd"], places=3)
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertIn("the summer of the year (June, July and August)", card["why"])

    def test_a_whole_year_asked_with_no_summer_is_read_as_before(self):
        card = self.ask("What was the average day-ahead price at SP15 in 2019?")
        self.assertEqual(card["id"], hub.NAME, card.get("refusal"))
        self.assertEqual(card["numbers"]["hours"], 8760)
        self.assertAlmostEqual(card["numbers"]["mean_usd"], round((SUMMER_HOURS * 80.0 + (8760 - SUMMER_HOURS) * 30.0) / 8760, 4), places=4)
        self.assertNotIn("summer", card["subtitle"])


class Refused(General):
    def refusal(self, question):
        card = self.ask(question)
        self.assertEqual(card["id"], "research_refusal", (question, card.get("subtitle")))
        return card["refusal"]

    def test_a_summer_held_under_99_percent_is_refused_with_the_count(self):
        said = self.refusal("What was the average day-ahead price at SP15 in the summer of 2017?")
        self.assertIn("2,148 of the 2,208 hours of June, July and August 2017", said)

    def test_a_summer_not_in_the_table_is_refused_with_the_count(self):
        self.assertIn("0 of the 2,208 hours", self.refusal("What was the average day-ahead price at SP15 in the summer of 2016?"))

    def test_a_summer_with_no_year_and_last_summer_are_refused_by_name(self):
        self.assertIn("a summer and no year", self.refusal("What was the average day-ahead price at SP15 in the summer?"))
        self.assertIn("a summer this answer does not read", self.refusal("What was the average day-ahead price at SP15 last summer?"))

    def test_a_winter_is_still_refused_by_name(self):
        # by the engine's list of conditions where it holds the seasons, else by the answer itself: a winter straddles two years
        self.assertIn("winter", self.refusal("What was the average day-ahead price at SP15 in the winter of 2018?"))
        with self.assertRaises(hub.NoData) as e:
            hub.summer_asked("What was the average day-ahead price at SP15 in the winter of 2018?")
        self.assertIn("a season this answer does not read (winter)", str(e.exception))

    def test_a_summer_and_a_whole_year_are_not_set_side_by_side_as_the_same_figure(self):
        # "in the summer of 2019, against 2018": the second side is asked with the summer too (the words before the comparison word)
        named = engine.sides_named("What was the average day-ahead price at SP15 in the summer of 2019, against 2018?", hub)
        self.assertEqual([q for _, q in named], ["What was the average day-ahead price at SP15 in the summer of 2019?",
                                                 "What was the average day-ahead price at SP15 in the summer of 2018?"])


if __name__ == "__main__":
    unittest.main()
