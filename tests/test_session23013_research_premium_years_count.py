"""Chain 910 (session 23013): the Research answer premium_years_count (warehouse/analysis/research/q_premium_years_count.py).

In how many of the last whole years the Texas evening premium was above or below a level named (the thirty's l02, a
lender's question). Pinned without the warehouse's tables: the pick (three wordings go to it; the two earlier premium
cards keep their own questions), the refusals, and, on a table MADE UP here in a temporary folder (invented premiums),
the count, the year left out because it is not whole, the span the answer does not read, and the Python file
reprinting every figure. RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

# made-up premiums, USD per MWh; 2031 is a year in progress (too few intervals)
PREM = {2024: 1.0, 2025: 4.0, 2026: 12.5, 2027: 9.99, 2028: 10.0, 2029: 10.01, 2030: 30.0, 2031: 99.0}


def table(folder, lacking=2031):
    with open(os.path.join(folder, "ercot_peak_premium_annual.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): the ERCOT peak premium by year\n# Retrieved: 20320105T000000Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,retrieved_at\n")
        for y, v in PREM.items():
            days = 366 if y % 4 == 0 else 365
            n = days * 96 if y != lacking else 1000
            f.write(f"ercot:HB_BUSAVG,peak_minus_midday_median,{y}-01-01T06:00:00Z,{v},2032-01-05T00:00:00Z\n")
            f.write(f"ercot:HB_BUSAVG,n_intervals,{y}-01-01T06:00:00Z,{n},2032-01-05T00:00:00Z\n")
            f.write(f"ercot:HB_NORTH,peak_minus_midday_median,{y}-01-01T06:00:00Z,777,2032-01-05T00:00:00Z\n")      # another hub, never read


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, lacking=2031):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d, lacking)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class ThePick(General):
    def test_three_wordings_go_to_it(self):
        for question in ("In how many of the last five whole years was the Texas evening premium above 10 dollars per MWh?",
                         "How many of the past five years saw ERCOT's evening peak premium over $10 per MWh?",
                         "Texas evening price premium: in how many of the last 5 years was it more than 10 USD per MWh?"):
            mod, _ = engine.pick(question)
            self.assertIsNotNone(mod, question)
            self.assertEqual(mod.NAME, "premium_years_count", question)

    def test_the_two_earlier_premium_cards_keep_their_questions(self):
        self.assertEqual(engine.pick("How far did the Texas evening price premium move from 2019 to 2025?")[0].NAME, "premium_years")
        self.assertEqual(engine.pick("How far has the evening price premium in Texas fallen as batteries were added, year by year?")[0].NAME,
                         "premium_batteries_texas")

    def test_a_held_grid_a_forecast_and_another_place_are_not_taken(self):
        for question in ("In how many of the last five years was the evening premium in New York above 10 dollars per MWh?",
                         "In how many of the next five years will the Texas evening premium be above 10 dollars per MWh?",
                         "In how many of the last five years was the California evening premium above 10 dollars per MWh?"):
            self.assertIsNone(engine.pick(question)[0], question)


class TheCount(General):
    def test_the_last_five_whole_years_strictly_above_the_level(self):
        card = self.ask("In how many of the last five whole years was the Texas evening premium above 10 dollars per MWh?")
        n = card["numbers"]
        self.assertEqual((n["first_year"], n["last_year"], n["years"]), (2026, 2030, 5))      # 2031 is in progress and is not counted
        self.assertEqual(n["years_counted"], 3)                                               # 12.5, 10.01 and 30.0; 10.0 is not above 10
        self.assertIn("in 3 of the 5 whole years from 2026 to 2030: 2026, 2029, 2030", card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
        self.assertIn("not a forecast", card["why"])

    def test_below_and_since(self):
        card = self.ask("In how many years since 2025 was the Texas evening premium below 10 dollars per MWh?")
        n = card["numbers"]
        self.assertEqual((n["first_year"], n["last_year"], n["way"]), (2025, 2030, "below"))
        self.assertEqual(n["years_counted"], 2)                                               # 4.0 and 9.99
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_span_named_is_five_years_and_said(self):
        card = self.ask("In how many years was the Texas evening premium at least 12 dollars per MWh?")
        self.assertEqual(card["numbers"]["years"], 5)
        self.assertIn("of the 5 whole years from 2026 to 2030", card["answers"])
        self.assertEqual(card["numbers"]["years_counted"], 2)

    def test_a_span_it_does_not_read_is_refused_not_answered_with_five(self):
        for question in ("In how many of the last twenty years was the Texas evening premium above 10 dollars per MWh?",
                         "In how many of the last 20 years was the Texas evening premium above 10 dollars per MWh?",
                         "In how many of the last ten years was the Texas evening premium above 10 dollars per MWh?"):      # only seven whole years held
            card = self.ask(question)
            self.assertEqual(card["id"], "research_refusal", question)

    def test_no_level_is_refused(self):
        card = self.ask("In how many of the last five years was the Texas evening premium high?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("names no level", card["refusal"])

    def test_a_year_not_whole_inside_the_span_is_refused(self):
        card = self.ask("In how many of the last five whole years was the Texas evening premium above 10 dollars per MWh?", lacking=2028)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("2028", card["refusal"])


if __name__ == "__main__":
    unittest.main()
