"""Chain 910 (session 23013): the Research answer battery_spread_hubs (warehouse/analysis/research/q_battery_spread_hubs.py).

At which ERCOT trading hub the average daily gap between the N dearest and the N cheapest real-time hours was widest
(the thirty's v01, a storage developer's question). Pinned without the warehouse's tables: the pick (three wordings go to
it; the hub price card and the battery card keep their own questions), the refusals, and, on a table MADE UP here in a
temporary folder (a year of invented 15-minute prices: each hub's price is 10 plus the local hour of the day times a
slope of its own), the gaps against arithmetic, the days counted, a year with a month lacking, and the Python file
reprinting every figure. RESEARCH_GENERAL is set to off for each test and put back after.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

YEAR = 2019                                             # a made-up year of made-up prices
SLOPE = {"HB_NORTH": 1.0, "HB_HOUSTON": 0.5, "HB_SOUTH": 0.75, "HB_WEST": 2.0}
DST_ON = dt.datetime(2019, 3, 10, 8)                    # 02:00 Central standard, in UTC
DST_OFF = dt.datetime(2019, 11, 3, 7)                   # 02:00 Central daylight, in UTC


def local_hour(t):
    return (t - dt.timedelta(hours=5 if DST_ON <= t < DST_OFF else 6)).hour


def table(folder, skip_month=None):
    """Every 15-minute interval of the Central year 2019 for the four hubs, and two rows the answer must not read."""
    t, end = dt.datetime(YEAR, 1, 1, 6), dt.datetime(YEAR + 1, 1, 1, 6)
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): ERCOT hub prices\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write("ts_utc,value,market,node,year,retrieved_at\n")
        while t < end:
            ts = t.strftime("%Y-%m-%dT%H:%M:%SZ")
            h = local_hour(t)
            month = (t - dt.timedelta(hours=5 if DST_ON <= t < DST_OFF else 6)).month
            if month != skip_month:
                for node, s in SLOPE.items():
                    f.write(f"{ts},{10 + h * s},ercot_rtm,{node},{YEAR},2020-02-02T02:02:02Z\n")
            t += dt.timedelta(minutes=15)
        f.write(f"{YEAR}-06-01T05:00:00Z,9999,ercot_dam,HB_WEST,{YEAR},2020-02-02T02:02:02Z\n")        # day-ahead: not read
        f.write(f"{YEAR}-06-01T05:00:00Z,9999,ercot_rtm,HB_HUBAVG,{YEAR},2020-02-02T02:02:02Z\n")      # the hub average: not ranked


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old


class ThePick(General):
    def test_three_wordings_go_to_it(self):
        for question in (
                "Over the last twelve months, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours, and how wide was it?",
                "Which ERCOT hub had the widest spread between its four most expensive and four least expensive real-time hours of the day, on average over the last twelve months?",
                "At which Texas trading hub was the daily gap between the 4 dearest and 4 cheapest real-time hours widest over the last twelve months?"):
            mod, _ = engine.pick(question)
            self.assertIsNotNone(mod, question)
            self.assertEqual(mod.NAME, "battery_spread_hubs", question)

    def test_the_neighbouring_cards_keep_their_questions(self):
        self.assertEqual(engine.pick("What was the mean day-ahead and real-time price at ERCOT's North hub in 2025, and the gap between them?")[0].NAME, "ercot_hub_price")
        self.assertEqual(engine.pick("In which hours of the year does a 2 hour battery in Texas earn half of its revenue?")[0].NAME, "battery_half_revenue_texas")

    def test_a_held_grid_a_forecast_another_grid_and_day_ahead_are_not_taken(self):
        for question in ("Which NYISO hub had the widest average daily gap between its four dearest and its four cheapest real-time hours?",
                         "Which ERCOT hub will have the widest daily gap between its dearest and cheapest hours next year?",
                         "Which CAISO hub had the widest gap between its four dearest and four cheapest real-time hours over the last twelve months?"):
            # chain 910 (session 23064): the day-ahead daily gap is this answer's now (ERCOT's hourly day-ahead prices); the day-ahead
            # wording was taken out of this list, and its pick is pinned in that session's test
            mod, _ = engine.pick(question)
            self.assertTrue(mod is None or mod.NAME != "battery_spread_hubs", question)


class TheGap(General):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.TemporaryDirectory()
        table(cls.dir.name)

    @classmethod
    def tearDownClass(cls):
        cls.dir.cleanup()

    def ask(self, question, folder=None):
        with tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=folder or self.dir.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_four_hours_at_each_end_against_arithmetic(self):
        card = self.ask(f"In {YEAR}, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours?")
        self.assertEqual(card["id"], "battery_spread_hubs", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["days"], n["hours_each_end"]), (365, 4))
        # hours 20 to 23 against 0 to 3 is a gap of 20 slopes; the 23-hour day gives 19.5 and the 25-hour day 20.5, so the year's mean is 20
        for node, s in SLOPE.items():
            self.assertAlmostEqual(n[node[3:].lower() + "_gap_usd_mwh"], 20 * s, places=4, msg=node)
        self.assertEqual((n["widest_hub"], n["narrowest_hub"]), ("West", "Houston"))
        self.assertAlmostEqual(n["hubs_apart_usd_mwh"], 30.0, places=4)
        self.assertEqual(n["widest_hub_widest_day"], f"{YEAR}-11-03")              # the 25-hour day: 20.5 slopes
        self.assertAlmostEqual(n["widest_hub_widest_day_gap_usd_mwh"], 41.0, places=4)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertIn("not what a battery earned", card["why"])
        self.assertNotIn("HUBAVG", card["csv_text"])
        for word in ("should", "better", "best place"):
            self.assertNotIn(word, (card["subtitle"] + " " + card["why"]).lower())

    def test_two_hours_at_each_end(self):
        card = self.ask(f"In {YEAR}, which ERCOT hub had the widest average daily gap between its two dearest and its two cheapest real-time hours?")
        n = card["numbers"]
        self.assertEqual(n["hours_each_end"], 2)
        self.assertAlmostEqual(n["west_gap_usd_mwh"], 22 * 2.0, places=4)          # hours 22 and 23 against 0 and 1, on every day of the year
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_number_of_hours_is_four_and_said(self):
        card = self.ask(f"In {YEAR}, at which ERCOT hub was the daily gap between the dearest and cheapest real-time hours widest?")
        self.assertEqual(card["numbers"]["hours_each_end"], 4)
        self.assertIn("No number of hours was named", card["answers"])

    def test_a_year_with_a_month_lacking_is_refused_and_the_month_named(self):
        with tempfile.TemporaryDirectory() as d:
            table(d, skip_month=7)
            card = self.ask(f"In {YEAR}, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours?", d)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn(f"{YEAR}-07", card["refusal"])

    def test_two_years_named_is_refused(self):
        card = self.ask(f"In {YEAR} and {YEAR - 1}, which ERCOT hub had the widest daily gap between its four dearest and four cheapest real-time hours?")
        self.assertEqual(card["id"], "research_refusal")


if __name__ == "__main__":
    unittest.main()
