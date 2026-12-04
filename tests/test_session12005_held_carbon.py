"""Samuel's ruling of 30 November 2026 (item 4 of docs/reviews/for-samuel-2026-11-30.md): the hub comparison gains the
carbon of the grids whose prices are held. The site's copy gives it by grid, from EIA-930's own public figures alone
(price_compare.held_carbon); the page's part is in site/scripts/test-compare-read.mjs (test_session7540). Made-up figures."""
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import price_compare as pc  # noqa: E402

WINDOWS = {"year": ("2026-10-01", "2026-11-01", "P1Y"), "month": ("2026-10-01", "2026-10-11", "P1M")}


class HeldCarbon(unittest.TestCase):
    def test_by_grid_and_from_eia_alone(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "carbon_intensity_daily.csv"), "w", encoding="utf-8", newline="") as f:
                f.write("# made up for a test\nentity,variable,ts_utc,value\n")
                for day in range(1, 32):
                    f.write(f"eia930:NYIS,intensity_generation,2026-10-{day:02d}T00:00:00Z,{200 + day}\n")
                    if day <= 9:
                        f.write(f"eia930:MISO,intensity_generation,2026-10-{day:02d}T00:00:00Z,400\n")
                    f.write(f"eia930:ERCO,intensity_generation,2026-10-{day:02d}T00:00:00Z,300\n")
            out = pc.held_carbon(d, WINDOWS, {"NYISO", "MISO"})
        self.assertEqual(out["year"], {"NYISO": {"days_held": 31, "days_due": 31, "intensity": 216.0},
                                       "MISO": {"days_held": 9, "days_due": 31}})          # under 90 percent of the days: none
        self.assertEqual(out["month"]["MISO"], {"days_held": 9, "days_due": 10, "intensity": 400.0})
        self.assertNotIn("ERCOT", out["year"])                                             # a grid shown has it on its rows

    def test_the_site_copy_carries_it(self):
        with open(os.path.join(ROOT, "warehouse", "derived", "price_compare.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn("held_carbon=by_grid", src)
        self.assertNotIn("read_prices", src[src.index("def held_carbon("):src.index("def build(")])


if __name__ == "__main__":
    unittest.main()
