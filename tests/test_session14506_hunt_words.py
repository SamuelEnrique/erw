"""Session 14506 (chain 805): three plain faults of words or precision on the weekly hunt's card.

The review of 7 December 2026 re-did the hunt's run of 5 December by hand and read its two open drafts, net imports on
stress days for CAISO and for ERCOT. Two of its five faults are mended here, each with its test, and a third is
documented and left for the owner's ruling (faults 2 and 3 are his words to rule on and are not touched):

    1  the card's third box was labelled "The three tests" and printed "5 of 3": the tests passed over a fixed 3, under
       a label that named a count, where five tests decide. The box now gives the tests passed over the tests that
       decided, and its label names no number.
    4  ERCOT's last value, 0.052 percent of demand, was printed "0.1", and the caption's "0.5", "0.1" and "A change of
       -0.5" did not subtract. The claim's two values and its change are now printed with one count of decimals, the
       pattern's own or more (hunt.claim_decimals): no value is printed coarser than its own first digit, and the
       printed last value less the printed first value is the printed change.
    5  "The direction holds in 5 of the 6 full years after 2019" stood over CAISO's series, whose yearly moves are 2
       down and 4 up: the line prints test 1's count, the later full years whose value lies on the claim's side of the
       first year's value (5 of 6). NOT mended: the count decides test 1 and stays, and the line's words are the
       owner's to rule on. One test here documents what the number counts.

The yearly values below are the two drafts' own CSVs of 5 December 2026 (computed by hunt_measures.stress_day_imports
from the ERW tables eia930_daily_demand and eia930_daily_total_interchange, EIA's Form 930 figures for ERCOT and CAISO).
Every other series here is made up for the test, never data. No network, no warehouse table, no model.
"""
import atexit
import decimal
import math
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIND = os.path.join(ROOT, "warehouse", "analysis", "findings")
sys.path.insert(0, FIND)
import hunt  # noqa: E402

P = next(p for p in hunt.PATTERNS if p["name"] == "stress_day_imports")      # one decimal, percent of demand
# (value, days that count) by year; 2026 is the year under way and not a full year
CAISO = {"2019": (21.578031391616015, 365.0), "2020": (22.380822408405983, 366.0), "2021": (18.88913635038117, 363.0),
         "2022": (19.208914030861962, 365.0), "2023": (7.930712535926099, 357.0), "2024": (10.746852783843435, 345.0),
         "2025": (11.479876538325403, 361.0), "2026": (9.196090477802962, 329.0)}
ERCOT = {"2019": (0.538294195847192, 363.0), "2020": (0.4511274623776745, 366.0), "2021": (0.7041239252152268, 363.0),
         "2022": (0.8017640628511846, 365.0), "2023": (0.4979369045427293, 360.0), "2024": (0.14869193767214403, 365.0),
         "2025": (0.051981430528207064, 362.0), "2026": (0.11425177987595342, 327.0)}
MADE_UP = {str(2019 + i): (v, 365.0) for i, v in enumerate([3.0, 2.0, 1.0, 2.5, 4.0])}   # fails some of the tests
SERIES = {"caiso": ("CAISO", CAISO), "ercot": ("ERCOT", ERCOT), "ercot_made_up": ("ERCOT, made up", MADE_UP)}
TABLES = ["eia930_daily_demand", "eia930_daily_total_interchange"]
NUMBER_WORDS = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")

_DIR = tempfile.mkdtemp(prefix="erw_test14506_")
atexit.register(shutil.rmtree, _DIR, True)
_BUILT = {}


def built(region):
    """(the draft's card, its claim) for one of SERIES, built once: build_draft draws the two pictures."""
    if region not in _BUILT:
        words, s = SERIES[region]
        c = hunt.test_claim(s, P, 2026)
        row = hunt.build_draft(P, region, words, s, c, "new: this pattern had not been drafted for this region", {}, list(TABLES), _DIR)
        _BUILT[region] = (row["card"], c)
    return _BUILT[region]


def claim_line(card):
    """The caption's second line as its three printed numbers: (first, last, change with its sign), as text."""
    line = card["hunt"]["caption"].split("\n")[1]
    num = r"\d[\d,]*(?:\.\d+)?"
    m = re.fullmatch(rf"\d{{4}}: (-?{num}) .+?\. \d{{4}}: (-?{num}) .+?\. A change of ([+-]{num}) .+\.", line)
    assert m, line
    return tuple(g.replace(",", "") for g in m.groups())


class TheTestsBox(unittest.TestCase):
    """Fault 1: the third box gives the tests passed over the tests that decided, under a label with no number in it."""

    def test_the_two_drafts_passed_five_of_five(self):
        for region in ("caiso", "ercot"):
            card, c = built(region)
            self.assertEqual(len(c["tests"]), 5, region)
            self.assertTrue(c["passed"], region)
            self.assertEqual(card["callouts"][2]["after"], {"period": "tests passed", "text": "5 of 5"}, region)

    def test_the_count_is_over_the_tests_that_decided(self):
        card, c = built("ercot_made_up")
        passed = sum(1 for t in c["tests"] if t["passed"])
        self.assertLess(passed, len(c["tests"]))
        self.assertEqual(card["callouts"][2]["after"]["text"], f"{passed} of {len(c['tests'])}")

    def test_no_box_prints_more_passed_than_there_are(self):
        for region in SERIES:
            a, b = built(region)[0]["callouts"][2]["after"]["text"].split(" of ")
            self.assertLessEqual(int(a), int(b), region)

    def test_the_label_names_no_number(self):
        for region in SERIES:
            label = built(region)[0]["callouts"][2]["label"]
            self.assertTrue(label.strip(), region)
            self.assertNotRegex(label, r"\d", region)
            for w in NUMBER_WORDS:
                self.assertNotRegex(label.lower(), rf"\b{w}\b", region)

    def test_the_years_on_its_side_are_still_test_1s_count(self):
        card, c = built("caiso")
        self.assertEqual(card["callouts"][2]["before"], {"period": "years on its side", "text": "5 of 6"})
        self.assertEqual((c["years_held"], c["years_after"]), (5, 6))


class ThePrintedFigures(unittest.TestCase):
    """Fault 4: the claim's two values and its change are printed so that none is coarser than its own first digit and
    the three subtract as printed."""

    def test_ercots_fact_line_prints_its_last_value_to_its_first_digit(self):
        card, _ = built("ercot")
        self.assertIn("0.05 percent of demand in 2025, down from 0.54 percent of demand in 2019.", card["subtitle"])
        self.assertNotIn("0.1 percent of demand in 2025", card["subtitle"])

    def test_ercots_caption_subtracts(self):
        card, _ = built("ercot")
        self.assertIn("2019: 0.54 percent of demand. 2025: 0.05 percent of demand. A change of -0.49 percent of demand.", card["hunt"]["caption"])

    def test_ercots_first_box_and_its_pictures_labels(self):
        card, _ = built("ercot")
        box = card["callouts"][0]
        self.assertEqual((box["before"]["text"], box["after"]["text"]), ("0.54 percent of demand", "0.05 percent of demand"))
        self.assertEqual(card["chart"]["decimals"], 2)           # card_image prints the marked point and the first year's line with it

    def test_caisos_figures_print_as_before(self):
        card, _ = built("caiso")
        self.assertIn("11.5 percent of demand in 2025, down from 21.6 percent of demand in 2019.", card["subtitle"])
        self.assertIn("2019: 21.6 percent of demand. 2025: 11.5 percent of demand. A change of -10.1 percent of demand.", card["hunt"]["caption"])
        self.assertEqual(card["chart"]["decimals"], 1)

    def test_the_three_printed_numbers_subtract_on_both_drafts(self):
        for region in ("caiso", "ercot"):
            first, last, change = (decimal.Decimal(x) for x in claim_line(built(region)[0]))
            self.assertEqual(last - first, change, region)

    def test_no_printed_value_is_off_by_more_than_half_its_own_first_digit(self):
        for region in ("caiso", "ercot"):
            card, c = built(region)
            first, last, change = (float(x) for x in claim_line(card))
            for printed, v in ((first, c["first"]), (last, c["last"]), (change, c["change"])):
                self.assertLessEqual(abs(printed - v), 0.5 * 10 ** math.floor(math.log10(abs(v))) + 1e-12, (region, printed, v))

    def test_the_cards_numbers_are_the_unrounded_ones(self):
        card, c = built("ercot")
        self.assertEqual((card["numbers"]["first"], card["numbers"]["last"]), (0.538294195847192, 0.051981430528207064))
        self.assertEqual(card["numbers"]["change"], 0.051981430528207064 - 0.538294195847192)
        self.assertEqual(card["chart"]["mark"]["value"], 0.051981)
        self.assertTrue(c["passed"])

    # the rule itself, on made-up numbers: (decimals of the two values, decimals of the change)
    def claim(self, first, last):
        return {"first": first, "last": last, "change": last - first}

    def test_the_rule_on_the_two_drafts(self):
        self.assertEqual(hunt.claim_decimals(P, built("ercot")[1]), (2, 2))
        self.assertEqual(hunt.claim_decimals(P, built("caiso")[1]), (1, 1))

    def test_a_pattern_whose_figures_already_print_right_keeps_its_decimals(self):
        self.assertEqual(hunt.claim_decimals(dict(P, decimals=2), self.claim(1.0, 5.0)), (2, 2))
        self.assertEqual(hunt.claim_decimals(dict(P, decimals=0), self.claim(3.0, 7.0)), (0, 0))        # whole numbers stay whole
        self.assertEqual(hunt.claim_decimals(dict(P, decimals=1), self.claim(0.0, 2.5)), (1, 1))        # a zero is printed as it is

    def test_one_more_decimal_when_the_rounded_numbers_do_not_subtract(self):
        # 1.0 and 2.1 with a change of 1.0 at one decimal; 1.04, 2.06 and 1.02 at two
        self.assertEqual(hunt.claim_decimals(dict(P, decimals=1), self.claim(1.04, 2.06)), (2, 2))

    def test_a_small_change_is_not_printed_as_zero(self):
        # 21.6 and 21.6 with a change of 0.0 at one decimal; 21.60, 21.64 and 0.04 at two
        self.assertEqual(hunt.claim_decimals(dict(P, decimals=1), self.claim(21.60, 21.64)), (2, 2))

    def test_at_most_four_decimals_more_then_the_change_is_printed_finer(self):
        # made up so that the rounded numbers subtract at none of one to five decimals: the two values are printed to
        # their first digit and the change with one decimal more, so a reader sees it is not their difference
        c = self.claim(0.04545455, 1.05454546)
        values, change = hunt.claim_decimals(dict(P, decimals=1), c)
        self.assertEqual((values, change), (2, 3))
        cap = hunt.caption_of(dict(P, decimals=1), "ERCOT, made up", dict(c, first_year="2019", last_year="2025", tests=built("ercot")[1]["tests"]), "Source: none.")
        self.assertIn("2019: 0.05 percent of demand. 2025: 1.05 percent of demand. A change of +1.009 percent of demand.", cap)

    def test_a_clock_claim_whose_values_do_not_subtract_by_design_keeps_its_decimals(self):
        # chain 795: an hour of the day that wraps at midnight is printed as measured (23.5, then 0.5) and its change is one hour
        self.assertEqual(hunt.claim_decimals(dict(P, decimals=1), {"first": 23.5, "last": 0.5, "change": 1.0}), (1, 1))


class TheDirectionLine(unittest.TestCase):
    """Fault 5, NOT mended (its words are the owner's to rule on): this documents what "The direction holds in k of the
    n full years after the first" counts today. k is test 1's count, the later full years whose value lies on the
    claim's side of the first year's value (years_held, the same number as the box "years on its side"); it is not a
    count of yearly moves. The count decides test 1 and is left as it is."""

    def test_the_line_prints_test_1s_count_of_sides_not_the_yearly_moves(self):
        card, c = built("caiso")
        values = [CAISO[y][0] for y in c["years"]]
        self.assertEqual((c["years"][0], c["years"][-1], c["direction"]), ("2019", "2025", "down"))
        below_the_first = sum(1 for v in values[1:] if v < values[0])
        moves_down = sum(1 for a, b in zip(values, values[1:]) if b < a)
        moves_up = sum(1 for a, b in zip(values, values[1:]) if b > a)
        self.assertEqual((below_the_first, len(values) - 1), (5, 6))                # by sides: 5 of the 6 later years lie below 2019's value
        self.assertEqual((moves_down, moves_up), (2, 4))                            # by yearly moves: 2 down and 4 up
        self.assertEqual((c["years_held"], c["years_after"]), (5, 6))               # what the claim holds, and test 1 reads
        self.assertEqual(c["tests"][0]["words"], "5 of the 6 full years after 2019 lie below 2019's value")
        self.assertTrue(card["subtitle"].endswith("The direction holds in 5 of the 6 full years after 2019."), card["subtitle"])
        self.assertEqual(card["callouts"][2]["before"], {"period": "years on its side", "text": "5 of 6"})


if __name__ == "__main__":
    unittest.main()
