"""Chain 910 (session 23016): the retail power answer reads "over the last twelve months" (the thirty's b04, the last of
the 24 answerable questions still refused: "What did industrial customers pay per kWh for electricity in Texas over the
last twelve months, against Arizona and against Ohio?").

The span is the last N months the tables hold (2 to 36), consecutive, summed as the answer sums a year. The tables here
are MADE UP in a temporary folder; the figures are worked by hand:

  Texas, industrial: November and December 2030 at USD 999 per MWh on 1 MWh (outside every span asked);
                     January to June 2031 at USD 50 on 100 MWh a month; July to December 2031 at USD 100 on 300 MWh a month
     the twelve months to December 2031: 2,400 MWh, revenue 50 x 600 + 100 x 1,800 = 210,000, so USD 87.50 per MWh, 8.75 cents
     the six months to December 2031: 1,800 MWh at USD 100, 10.00 cents
  Arizona, industrial: every month at USD 60 on 50 MWh: 6.00 cents; Texas less Arizona over the twelve months: 2.75 cents
  Ohio, industrial: as Arizona with June 2031 missing: its last twelve months held are not consecutive, and nothing is filled

No model: RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_retail_power as retail  # noqa: E402
from research_common import NoData  # noqa: E402

MONTHS = ["2030-11", "2030-12"] + [f"2031-{m:02d}" for m in range(1, 13)]


def texas(month):
    if month < "2031-01":
        return 999.0, 1.0
    return (50.0, 100.0) if month <= "2031-06" else (100.0, 300.0)


def tables(folder):
    price, sales = [], []
    for code, rule, skip in (("TX", texas, ()), ("AZ", lambda m: (60.0, 50.0), ()), ("OH", lambda m: (60.0, 50.0), ("2031-06",))):
        for m in MONTHS:
            if m in skip:
                continue
            p, s = rule(m)
            price.append(f"eia:retail_price:{code}:IND,retail_price,{m}-01T00:00:00Z,{p},2032-01-05T00:00:00Z")
            sales.append(f"eia:retail_sales:{code}:IND,retail_sales,{m}-01T00:00:00Z,{s},2032-01-05T00:00:00Z")
            sales.append(f"eia:customers:{code}:IND,customers,{m}-01T00:00:00Z,10,2032-01-05T00:00:00Z")
    for name, rows in (("eia_retail_electricity_prices", price), ("eia_retail_sales_monthly", sales)):
        with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20320105T000000Z (UTC) by a test fixture\nentity,variable,ts_utc,value,retrieved_at\n"
                    + "\n".join(rows) + "\n")


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, checks=True):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=checks, log=lambda *a: None)


class TheSpanAsked(General):
    def test_the_words_and_the_numbers(self):
        for q, n in (("over the last twelve months", 12), ("in the past 12 months", 12), ("over the trailing twelve months", 12),
                     ("over the last six months", 6), ("in the latest 24 months", 24), ("in 2025", None), ("last month", None), ("", None)):
            self.assertEqual(retail.months_back(q), n, q)
        for q in ("over the last 48 months", "over the past 1 months"):
            with self.assertRaises(NoData) as e:
                retail.months_back(q)
            self.assertIn("2 to 36 months", str(e.exception), q)


class TheTwelveMonths(General):
    def test_one_state_the_last_twelve_months_held(self):
        card = self.ask("What did industrial customers pay per kWh for electricity in Texas over the last twelve months?")
        self.assertEqual(card["id"], "retail_power", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["months"], n["first_month"], n["last_month"]), (12, "2031-01", "2031-12"))      # 2030's two months are outside
        self.assertEqual((n["price_usd_mwh"], n["price_cents_kwh"], n["sales_mwh"], n["customers"]), (87.5, 8.75, 2400, 10))
        self.assertTrue(card["subtitle"].startswith("In the twelve months to December 2031, industrial customers in Texas paid an average 8.75 cents per kWh "
                                                    "(USD 87.5 per MWh)"), card["subtitle"])
        self.assertIn("the last 12 months held: the span ends with the latest month held, not with today", card["why"])
        self.assertIn("The period's price is the monthly prices weighted by each month's sales", card["why"])
        self.assertIn("in the twelve months to December 2031", card["answers"])
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_six_months_and_the_sales_asked(self):
        card = self.ask("What did industrial customers pay per kWh for electricity in Texas over the last six months?")
        self.assertEqual((card["numbers"]["months"], card["numbers"]["price_cents_kwh"], card["numbers"]["sales_mwh"]), (6, 10, 1800))
        self.assertIn("In the six months to December 2031", card["subtitle"])
        card = self.ask("How much electricity was sold to industrial customers in Arizona over the last twelve months?")
        self.assertEqual(card["numbers"]["sales_mwh"], 600)
        self.assertTrue(card["subtitle"].startswith("In the twelve months to December 2031, 600 MWh of electricity was sold to industrial customers in Arizona"),
                        card["subtitle"])

    def test_the_thirty_s_b04_side_by_side(self):
        card = self.ask("What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona?")
        self.assertEqual(card["id"], "retail_power", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["texas_price_cents_kwh"], n["arizona_price_cents_kwh"], n["sides_apart"]), (8.75, 6, 2.75))
        self.assertEqual((n["texas_first_month"], n["arizona_first_month"]), ("2031-01", "2031-01"))
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_a_side_with_a_month_missing_refuses_the_whole(self):
        card = self.ask("What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio?",
                        checks=False)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("the side Ohio is not answered", card["refusal"])
        self.assertIn("are not consecutive (2030-12 to 2031-12); a month not held is not filled", card["refusal"])


class WhatIsStillRefusedOrUnchanged(General):
    def test_each_month_and_two_periods_are_refused_by_name(self):
        for q, words in (("What did industrial customers pay per kWh for electricity in Texas in each of the last twelve months?", "not a figure for each month"),
                         ("What did industrial customers pay per kWh for electricity in Texas month by month in 2031?", "not a figure for each month"),
                         ("What did industrial customers pay per kWh for electricity in Texas over the last twelve months of 2031?", "a span of months ending now and a year"),
                         ("What did industrial customers pay per kWh for electricity in Texas over the last year?", "without naming the year")):
            with self.assertRaises(NoData) as e:
                retail.read_question(q)
            self.assertIn(words, str(e.exception), q)

    def test_a_year_and_no_period_are_read_as_before(self):
        # the made-up year is after today's, which the engine refuses as a forecast before any answer: the answer is asked directly
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            rows, meta = retail.compute(d, question="What did industrial customers pay per kWh for electricity in Texas in 2031?")
        n = retail.numbers(rows)
        words = retail.card(rows, meta, n)
        self.assertEqual((n["months"], n["price_cents_kwh"], meta["back"]), (12, 8.75, None))
        self.assertTrue(words["subtitle"].startswith("In 2031, industrial customers in Texas paid an average 8.75 cents per kWh"), words["subtitle"])
        self.assertIn("The year's price is the monthly prices weighted by each month's sales, which is the year's revenue over its sales", words["why"])
        card = self.ask("What did industrial customers pay per kWh for electricity in Texas?")
        self.assertEqual((card["numbers"]["months"], card["numbers"]["price_cents_kwh"]), (1, 10))
        self.assertIn("In December 2031", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
