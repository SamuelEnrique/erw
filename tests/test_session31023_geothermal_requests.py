"""Session 31023: the geothermal capacity that asked for a grid connection, by year, from Berkeley Lab's queue file. No network, no table
on disk: made-up rows in the form of the table."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import fit  # noqa: E402
import series as sr  # noqa: E402

COLS = ["region", "q_year", "q_status", "type_1", "type_2", "type_3", "mw_1", "mw_2", "mw_3"]


def points(*rows, now="2026-12-22"):
    return dict(sr.event_points("lbnl_interconnection_queue", "geothermal_requested_mw", pd.DataFrame(rows, columns=COLS), now))


class TheRequests(unittest.TestCase):
    def test_each_year_sums_the_geothermal_part_and_a_year_with_none_is_zero(self):
        p = points(("West", "2023.0", "withdrawn", "Geothermal", "", "", "20.0", "", ""),
                   ("CAISO", "2025.0", "active", "Solar", "Geothermal", "", "100", "47.4", ""),
                   ("West", "2025.0", "active", "Geothermal", "", "", "600", "", ""),
                   ("West", "2024.0", "active", "Solar", "", "", "90", "", ""),
                   ("West", "", "operational", "Geothermal", "", "", "13", "", ""))
        self.assertEqual(p, {"2023-01-01": 20.0, "2024-01-01": 0.0, "2025-01-01": 647.4})

    def test_a_held_grid_is_left_out_and_the_year_under_way_is_not_drawn(self):
        p = points(("MISO", "2024", "operational", "Geothermal", "Other", "", "8", "", ""), ("West", "2024", "active", "Geothermal", "", "", "5", "", ""),
                   ("West", "2026", "active", "Geothermal", "", "", "7", "", ""))
        self.assertEqual(p, {"2024-01-01": 5.0, "2025-01-01": 0.0})

    def test_a_file_with_no_geothermal_request_gives_nothing(self):
        self.assertEqual(points(("West", "2024", "active", "Solar", "", "", "5", "", "")), {})

    def test_the_niche_asks_for_it_first(self):
        self.assertIn("geothermal_requested_mw", str(fit.BY_KEY["geothermal_power"]["own"][0]))


if __name__ == "__main__":
    unittest.main()
