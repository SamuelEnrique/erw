"""Session 31035 (chain 975): EIA prints some planned closings as a year with no month. The month is never made up, and the year is kept."""
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia860  # noqa: E402


class ClosingYear(unittest.TestCase):
    def test_a_year_with_no_month_keeps_its_year(self):
        year, month = pd.Series(["2030", "2028", ""]), pd.Series(["", "12", ""])
        self.assertEqual(list(eia860.month_date(year, month)), ["", "2028-12-01", ""])      # no month is made up
        self.assertEqual(list(eia860.year_only(year)), ["2030", "2028", ""])


if __name__ == "__main__":
    unittest.main()
