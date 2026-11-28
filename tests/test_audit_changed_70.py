"""Session 11419 (chain 770, part E, docs/reviews/changed-since-audit-2026-11-28.md, section "Gate 4 of 28 November",
finding 70, for Samuel's ruling; the desk's builder, not changed here).

Gate 4 (`4b009a27a`) added a weekly step to the data machine's run, on Sundays only:
`eia930_emissions.py --more --days 10`, which writes EIA's hourly CO2 for 17 authorities and 13 regions into
eia930_all_emissions, ten days at a time. Gate 3's regions builder (warehouse/derived/siting_regions.py,
build_mix_carbon) already turns those rows into a place's carbon intensity where carbon_intensity_hourly has none,
and prints it as the figure of the last 12 whole months, with no floor on the hours it rests on (the five calendar
years beside it need 80 percent of their hours; the 12-month figure needs one hour).

So the first build in December, after the first Sunday pull (29 November: the UTC days 19 to 28 November), would
print for each of those places (27 on today's files: the 17 authorities' files and 10 regions', CAL, CAR, CENT,
FLA, MIDA, MIDW, NW, SE, SW and TEN, whose intensity is null today) a "last 12 months" carbon intensity that rests on at most 240 of the period's 8,760
hours (2.7 percent), unless the authorities' and regions' history is pulled whole once before then.

test_measure passes on main and says what the builder does. test_the_period_figure_needs_its_hours fails on main and
shows the finding: the fix (a floor like the years', or a whole pull first) waits for a ruling and the desk.
"""
import os
import sys
import unittest
from datetime import date

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import siting_regions as sr  # noqa: E402

PLACE = {"code": "TVA", "kind": "authority", "members": ["TVA"], "tz": "America/Chicago"}


def ten_days():
    """What the first Sunday pull writes for one authority: the ten whole UTC days before 29 November 2026, hourly,
    as build_mix_carbon's extra rows (consumed CO2 over demand, kgCO2/MWh). The value is a placeholder of the test's
    own, not a figure of any place: the test is about how many hours the printed figure rests on."""
    ts = pd.date_range("2026-11-19T00:00:00Z", "2026-11-28T23:00:00Z", freq="h")
    return pd.DataFrame({"ba": "TVA", "ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "v": 400.0, "from_emissions": True})


def build():
    P = sr.Periods(today=date(2026, 12, 1))
    S = sr.Sources({})
    fuel = pd.DataFrame({"code": pd.Series(dtype=str), "variable": pd.Series(dtype=str), "v": pd.Series(dtype=float)})
    return P, sr.build_mix_carbon(PLACE, P, S, fuel, ten_days())


class Measure(unittest.TestCase):
    def test_measure(self):
        P, sec = build()
        self.assertEqual(P.label, "2025-12-01..2026-11-30")
        self.assertEqual(P.hours, 8760)
        held = len(ten_days())
        self.assertEqual(held, 240)
        self.assertAlmostEqual(100 * held / P.hours, 2.74, places=2)
        # the builder prints the figure for the whole 12 months from those 240 hours
        self.assertEqual(sec["intensity"]["period"], P.label)
        self.assertIsNotNone(sec["intensity"]["v"])
        self.assertIsNone(sec["intensity"]["held"])
        # the five years beside it are each null: they need 80 percent of their hours
        self.assertTrue(all(v is None for v in sec["intensity"]["years"]["v"]))


class Finding70(unittest.TestCase):
    def test_the_period_figure_needs_its_hours(self):
        """Fails on main: a 12-month figure resting on 2.7 percent of its hours is printed as the period's."""
        P, sec = build()
        cell = sec["intensity"]
        if cell["v"] is not None:
            self.assertGreaterEqual(len(ten_days()), sr.YEAR_FLOOR * P.hours,
                                    "the last 12 months' carbon intensity is printed from 240 of 8,760 hours")


if __name__ == "__main__":
    unittest.main()
