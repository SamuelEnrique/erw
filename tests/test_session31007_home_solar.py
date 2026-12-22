"""Session 31005: home_solar_net_metering_annual. No network, no table on disk: made-up rows only."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import home_solar_net_metering as hs  # noqa: E402

A, B = hs.VARIABLES


def table(*rows):
    return pd.DataFrame([dict(entity=e, geo=g, ts_utc=f"{y}-01-01T00:00:00Z", variable=v, value=str(n)) for e, g, y, v, n in rows])


class HomeSolar(unittest.TestCase):
    def test_the_us_leaves_the_territories_out_and_runs_across_the_renamed_column(self):
        got = hs.count(table(("u1", "US-CA", 2020, A, 5000), ("u2", "US-PR", 2020, A, 900), ("u1", "US-CA", 2021, B, 6000), ("u3", "US-NV", 2021, B, 10)))
        self.assertEqual(got["US"], {2020: 5000, 2021: 6010})
        self.assertEqual(got["US-PR"], {2020: 900})
        rows = hs.rows(got)
        self.assertIn(("home_solar:US", "US", 2021, "systems_added", 1010), rows)
        self.assertFalse([r for r in rows if r[1] == "US-NV"])      # under the least a state is written at

    def test_a_count_that_is_not_eias_stops_the_build(self):
        hs.check({2020: 7}, {2020: 7})
        for us in ({2020: 8}, {}):
            with self.assertRaises(RuntimeError):
                hs.check(us, {2020: 7})

    def test_one_utility_twice_or_both_names_in_a_year_stops_the_build(self):
        for rows in ([("u1", "US-CA", 2020, A, 1), ("u1", "US-CA", 2020, A, 1)], [("u1", "US-CA", 2020, A, 1), ("u2", "US-CA", 2020, B, 1)]):
            with self.assertRaises(RuntimeError):
                hs.count(table(*rows))


if __name__ == "__main__":
    unittest.main()
