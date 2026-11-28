"""Session 11410 (the grid views' second audit, finding 2): /congestion's hours of the day are numbered by their start.

The two hour-by-month tables label their columns 0 to 23. The connector stamps an hour by its start (SPP's
GMTIntervalEnd less one hour; CAISO's INTERVALSTARTTIME_GMT) and the builder's `hod` is the local hour of that start, so
column 17 is the hour from 17:00 to 18:00. Both operators' files, and a trader's sheet, number the hours 1 to 24 by their
end (SPP's Interval, CAISO's OPR_HR), where that hour is hour ending 18. The page said only "Hours of the day in Central
clock time", so a reader matching the table to an hourly product was an hour off.

The first class shows the code (passes on main). The second holds the words of the fix (fails on main).
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FILE = os.path.join(ROOT, "site", "data", "conditions", "congestion.json")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheHourIsItsStart(unittest.TestCase):
    def test_the_connector_stamps_the_start(self):
        c = src("warehouse", "connectors", "grid_congestion.py")
        self.assertIn('x["ts"] = spp_time(x["GMTIntervalEnd"]) - pd.Timedelta(hours=1)', c)
        self.assertIn("INTERVALSTARTTIME_GMT", c)

    def test_the_builder_takes_the_local_hour_of_the_start(self):
        b = src("warehouse", "derived", "congestion_page.py")
        self.assertIn('d["hod"] = d["local"].dt.hour', b)
        self.assertIn("grid[mo - 1, hr] = n", b)

    @unittest.skipUnless(os.path.exists(FILE), "the congestion file is not on this machine")
    def test_the_tables_hold_24_columns_numbered_from_zero(self):
        with open(FILE, encoding="utf-8") as f:
            F = json.load(f)
        O = F["constraints"]["spp"]
        c = O["constraints"][O["top"][O["years"][-1]]["by_cost"][0]]
        self.assertEqual([len(r) for r in c["hod_month"]], [24] * 12)
        self.assertEqual(sum(sum(r) for r in c["hod_month"]), c["hours"])

    def test_the_page_labels_the_columns_0_to_23(self):
        p = src("site", "app", "congestion", "page.tsx")
        self.assertIn("Array.from({ length: 24 }, (_, h) => <th", p)


class TheWordsSayWhichHour(unittest.TestCase):
    def test_under_each_table(self):
        p = src("site", "app", "congestion", "page.tsx")
        self.assertIn("Hour 0 is the hour from midnight to 1:00, which the operators' files call hour ending 1; hour 17 is hour ending 18.", p)
        self.assertIn("note={<>Hours of the day in {O.time}. {HOUR_WORDS}</>}", p)
        self.assertIn("note={<>Hours of the day in {p.time}. {HOUR_WORDS} Positive", p)

    def test_the_decision_and_the_note(self):
        self.assertIn("hour 0 is the hour from midnight to 1:00, which the operators' files call hour ending 1.", src("site", "app", "congestion", "Decisions.tsx"))
        self.assertIn("hour 0 on the page is hour ending 1", src("docs", "methods", "grid_congestion.md"))


if __name__ == "__main__":
    unittest.main()
