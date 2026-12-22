"""Session 31022: geothermal_additions_annual. No network, no table on disk: made-up rows in the form of the input tables."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import geothermal_additions as g  # noqa: E402


def units(*rows, vintage="2026-10"):
    return pd.DataFrame([dict(entity_id=i, operating_year=str(y), nameplate_mw=str(mw), vintage=vintage) for i, y, mw in rows],
                        columns=["entity_id", "operating_year", "nameplate_mw", "vintage"])


def values(operating, retired):
    return {(v, t[:4]): x for v, t, x, _ in g.years(operating, retired)}


class TheYears(unittest.TestCase):
    def test_a_unit_since_retired_counts_in_the_year_it_started(self):
        v = values(units(("a", 2022, 10.5), ("b", 2022, 20)), units(("c", "2022.0", 5)))
        self.assertEqual((v["added_mw", "2022"], v["units", "2022"]), (35.5, 3))

    def test_a_year_with_no_unit_is_zero_and_the_year_under_way_is_not_written(self):
        v = values(units(("a", 2022, 10), ("b", 2026, 43)), units())
        self.assertEqual((v["added_mw", "2023"], v["units", "2023"]), (0.0, 0))
        self.assertEqual({y for _, y in v}, {str(y) for y in range(2001, 2026)})

    def test_a_unit_on_both_lists_with_no_year_or_no_unit_at_all_stops_the_build(self):
        for op, re_ in ((units(("a", 2022, 1)), units(("a", 2022, 1))), (units(("a", "", 1)), units()), (units(), units(("a", 2022, 1)))):
            with self.assertRaises(RuntimeError):
                g.years(op, re_)


if __name__ == "__main__":
    unittest.main()
