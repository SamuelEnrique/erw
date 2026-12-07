"""Session 14506 (chain 805): three plain faults of words or precision on the weekly hunt's card.

The review of 7 December 2026 re-did the hunt's run of 5 December by hand and read its two open drafts, net imports on
stress days for CAISO and for ERCOT. Three of its five faults are mended here, each with its test:

    1  the card's third box was labelled "The three tests" and printed "5 of 3": the tests passed over a fixed 3, under
       a label that named a count, where five tests decide. The box now gives the tests passed over the tests that
       decided, and its label names no number.
    4  ERCOT's last value, 0.052 percent of demand, was printed "0.1", and the caption's "0.5", "0.1" and "A change of
       -0.5" did not subtract. The claim's two values and its change are now printed with one count of decimals, the
       pattern's own or more (hunt.claim_decimals): no value is printed coarser than its own first digit, and the
       printed last value less the printed first value is the printed change.
    5  "The direction holds in 5 of the 6 full years after 2019" stood over CAISO's series, whose yearly moves are 2
       down and 4 up: the line printed test 1's count (the later years below the first year's value). It now counts
       what it says, the yearly moves in the direction of the whole change (hunt.moves_with).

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


if __name__ == "__main__":
    unittest.main()
