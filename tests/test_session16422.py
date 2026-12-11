"""Chain 860, session 16422: the number a Research card shows big for a typed question answered by the planner.

With the seven tables in the live set the planner answered "the average residential retail electricity price in Texas
in 2025" as "The simple mean of the 12 monthly Texas residential prices ... is 154.13 USD/MWh", and the card's number
was 12: the first number of the sentence the Python file printed again was the count of rows read. On 10 December
the same rule gave s03's card 31 (the days of October). general.pick_head now takes a number that is not a count of
the rows read and, written whole, is a whole value printed; only when no number of the sentence is one, the first as
before. No model call and no network: the recorded planner answer (tests/fixtures/c860_planner_c01.json) is built
into a card from the warehouse's own copy when that table is on the machine, and skipped otherwise.
"""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RES = os.path.join(ROOT, "warehouse", "analysis", "research")


def setUpModule():
    os.environ["RESEARCH_GENERAL"] = "off"
    sys.path.insert(0, RES)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class PickHead(unittest.TestCase):
    def setUp(self):
        import general
        self.g = general

    def test_not_the_count_of_rows(self):
        h = self.g.pick_head([(12.0, 0), (154.13, 2), (12.0, 0)], {"r1.all.value": "154.133333", "r1.all.n": "12"})
        self.assertEqual((h["key"], h["as_written"]), ("r1.all.value", "154.13"))

    def test_not_a_day_of_a_range_read_as_a_fraction(self):
        nums = [(31.0, 0), (1.0, 0), (31.0, 0), (34.47, 2), (33.70, 2), (0.76, 2)]
        printed = {"r1.all.value": "-0.764965", "r1.all.n": "31", "r2.all.value": "34.46861", "r2.all.n": "31",
                   "r3.all.value": "33.703648", "r3.all.n": "31"}
        h = self.g.pick_head(nums, printed)
        self.assertEqual((h["key"], h["as_written"]), ("r2.all.value", "34.47"))

    def test_unchanged_when_the_first_number_is_the_value(self):
        h = self.g.pick_head([(86.72, 2), (1.0, 0)], {"r1.all.value": "86.72", "r1.all.n": "1"})
        self.assertEqual((h["key"], h["as_written"]), ("r1.all.value", "86.72"))

    def test_a_count_still_stands_when_nothing_else_is_printed(self):
        h = self.g.pick_head([(3.0, 0)], {"r1.all.n": "3"})
        self.assertEqual((h["key"], h["as_written"]), ("r1.all.n", "3"))

    def test_a_rounded_value_still_stands_when_nothing_else_is_printed(self):
        h = self.g.pick_head([(38.0, 0)], {"r1.all.value": "38.04", "r1.all.n": "31"})
        self.assertEqual((h["key"], h["as_written"]), ("r1.all.value", "38"))

    def test_a_year_is_never_the_number(self):
        self.assertIsNone(self.g.pick_head([(2025.0, 0)], {"r1.all.value": "2025"}))


class Recorded(unittest.TestCase):
    def test_the_texas_price_card_shows_the_price(self):
        import general
        out = os.environ.get("ERW_DATA_DIR") or os.path.join(ROOT, "warehouse", "output")
        if not os.path.exists(os.path.join(out, "eia_retail_electricity_prices.csv")):
            self.skipTest("eia_retail_electricity_prices is not on this machine")
        p = json.loads(read(os.path.join(ROOT, "tests", "fixtures", "c860_planner_c01.json")))
        with mock.patch.object(general, "plan", side_effect=AssertionError("no model call in a test")), tempfile.TemporaryDirectory() as d:
            card = general.answer(p["question"], out, d, planned=p, log=lambda *_: None)
        self.assertNotEqual(card["id"], "research_refusal", card.get("refusal"))
        self.assertEqual(card["headline"]["as_written"], "154.13")
        self.assertEqual(card["headline"]["key"], "r1.all.value")


class Words(unittest.TestCase):
    def test_no_em_dash(self):
        for p in ("warehouse/analysis/research/general.py", "tests/test_session16422.py", "tests/fixtures/c860_planner_c01.json"):
            self.assertNotIn(chr(0x2014), read(os.path.join(ROOT, p)), p)


if __name__ == "__main__":
    unittest.main()
