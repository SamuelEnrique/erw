"""Session 31024: what companies paid in bonus bids for federal geothermal leases, by year, from the Office of Natural Resources Revenue's
monthly file. No network, no table on disk: made-up rows in the form of the table."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import fit  # noqa: E402
import series as sr  # noqa: E402

COLS = ["ts_utc", "value", "x_land_class", "x_lease_type", "x_revenue_type"]
END = ("2025-12-01T00:00:00Z", "5", "Federal", "Oil & Gas", "Royalties")


def points(*rows, now="2026-12-22"):
    return dict(sr.event_points("onrr_revenue_monthly", "geothermal_bonus_bids", pd.DataFrame(rows, columns=COLS), now))


class TheBids(unittest.TestCase):
    def test_a_year_sums_the_federal_bonus_alone_and_a_year_with_none_is_zero(self):
        p = points(("2023-04-01T00:00:00Z", "1500000", "Federal", "Geothermal", "Bonus"), ("2023-09-01T00:00:00Z", "-250000", "Federal", "Geothermal", "Bonus"),
                   ("2023-09-01T00:00:00Z", "9000000", "Federal", "Geothermal", "Royalties"), ("2023-09-01T00:00:00Z", "9000000", "Federal", "Oil & Gas", "Bonus"),
                   ("2025-02-01T00:00:00Z", "3000000", "Federal", "Geothermal", "Bonus"), END)
        self.assertEqual(p, {"2023-01-01": 1.25, "2024-01-01": 0.0, "2025-01-01": 3.0})

    def test_a_year_the_file_holds_in_part_is_not_drawn(self):
        self.assertEqual(points(("2024-02-01T00:00:00Z", "3000000", "Federal", "Geothermal", "Bonus"), ("2025-08-01T00:00:00Z", "4000000", "Federal", "Geothermal", "Bonus")),
                         {"2024-01-01": 3.0})

    def test_a_file_with_no_geothermal_bonus_gives_nothing(self):
        self.assertEqual(points(END), {})

    def test_the_niche_asks_for_it_among_its_first(self):
        self.assertIn("geothermal_bonus_bids", str(fit.BY_KEY["geothermal_power"]["own"][:2]))


if __name__ == "__main__":
    unittest.main()
