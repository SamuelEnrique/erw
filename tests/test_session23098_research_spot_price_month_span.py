"""Chain 910 (session 23098): a spot price over a span of months named, against the same months a year before (the eleventh thirty's mb06,
"How did Henry Hub's average price over December 2024 to February 2025 compare with the same months a year earlier?", refused as naming two
months not a year apart).

The day card's period_of reads a span of whole months as written (research_common.month_span, session 23095): the mean of its trading
days, its first and last, highest and lowest, against the same months a year before. On test 23012's made-up table (Henry Hub on the 5th
and the 20th of each month, 2019 to 2023, and 5 January 2024; WTI 2020 to 2023 with no trading day in July 2021); no table of the
warehouse, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23012_research_spot_price_years import write_table  # noqa: E402


def ask(question):
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        write_table(d)
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class TheSpan(unittest.TestCase):
    def test_mb06_wording_across_a_year_end(self):
        card = ask("How did Henry Hub's average price over December 2021 to February 2022 compare with the same months a year earlier?")
        self.assertEqual(card["id"], "spot_price_day", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas averaged USD 1.33 per MMBtu over the 6 trading days of December 2021 to "
                                                    "February 2022, down 33.3% from USD 2.00 in December 2020 to February 2021"), card["subtitle"])

    def test_a_span_in_one_year_and_its_other_spellings(self):
        for q in ("What was the average Henry Hub price from March through May 2023?", "Henry Hub, March-May 2023, against the same months of 2022?"):
            card = ask(q)
            self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas averaged USD 3.50 per MMBtu over the 6 trading days of March to May "
                                                        "2023, up 133.3% from USD 1.50 in March to May 2022"), card["subtitle"])

    def test_a_month_not_held_or_a_span_not_over_is_refused_by_name(self):
        card = ask("What was the average WTI spot price over May to August 2021?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("in 2021-07", card["refusal"])
        card = ask("What was Henry Hub's average price over December 2023 to February 2024?")
        self.assertIn("December 2023 to February 2024 is not over in the table", card["refusal"])
        card = ask("What was Henry Hub's average price from January 2021 to June 2022?")
        self.assertIn("a span of more than twelve months", card["refusal"])

    def test_one_month_is_as_before(self):
        card = ask("What was Henry Hub's average price in March 2023?")
        self.assertTrue(card["subtitle"].startswith("Henry Hub natural gas averaged USD 3.50 per MMBtu over the 2 trading days of March 2023, up "
                                                    "133.3% from USD 1.50 in March 2022"), card["subtitle"])


if __name__ == "__main__":
    unittest.main()
