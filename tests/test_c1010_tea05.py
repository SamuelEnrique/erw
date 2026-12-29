"""Chain 1010, item TEA-05 (session 49101): the watch list's battery line says which grids its total leaves out.

Energy Research Warehouse (ERW). The line watch_battery_discharge_us was titled "Batteries discharging, Lower 48". Its
rows are EIA-930's Lower 48 total of battery output, and California's, New York's and PJM's grid operators report no
battery output to EIA-930 (docs/methods/storage.md: "CISO, NYIS, PJM | none"). On most days both hold, that total is
below California's own battery discharge alone, so "Lower 48" names more than the line counts. The title now says
"Batteries discharging, without California, New York and PJM", and the label, which opens every sentence the line
writes, says the same.

    python -m unittest tests.test_c1010_tea05 -v
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheBatteryLine(unittest.TestCase):
    def spec(self):
        import watch
        return next(s for s in watch.WATCH if s["name"] == "watch_battery_discharge_us")

    def test_the_title_names_what_is_left_out(self):
        self.assertEqual(self.spec()["title"], "Batteries discharging, without California, New York and PJM")

    def test_the_label_does_not_call_it_the_lower_48(self):
        label = self.spec()["label"]
        self.assertNotIn("Lower 48", label)
        self.assertIn("without California, New York and PJM", label)
        self.assertIn("daily mean of the week", label)

    def test_the_rows_read_are_the_same(self):
        s = self.spec()
        self.assertEqual((s["table"], s["entity"], s["variable"], s["by"], s["how"], s["unit"]),
                         ("storage_daily_cycle", "eia930:US48", "mwh_discharged", "week", "mean", "MWh a day"))

    def test_the_method_still_says_which_three_report_nothing(self):
        m = src("docs", "methods", "storage.md")
        self.assertIn("| CISO, NYIS, PJM | none (the API returns 0 rows) |", m)


if __name__ == "__main__":
    unittest.main()
