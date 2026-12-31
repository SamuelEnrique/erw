"""Chain 1013, session 49302: the All grids tab's hourly carbon intensity is levelled with its table each night.

site/data/siting/carbon.json's `hourly` was built by hand (16 November 2026, hours to 12 November) while the price
windows it must cover moved on each night. On 30 December 2026 California's window became January to December 2026, the
file covered 88.7 percent of the electrolyzer's hours (4,266 of 4,807; lib/siting.ts asks 90), the tab fell back to the
annual rate and tests/test_session707.py refused the night's commit. warehouse/derived/siting_page.py --carbon-hourly
levels that key alone (dm_siting_carbon), every year from 2025 to the table's newest (the years were fixed at 2025 and
2026), and refuses a table older than the file. The values below are test values in temporary files, not data.
No request, no model call."""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import siting_page as sp  # noqa: E402

INDEX = {"grids": {"caiso": {"std_hours_behind_utc": 8}}, "blank": {}}


def table(d, rows):
    p = os.path.join(d, f"{sp.HOURLY_TABLE}.csv")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("# a test table\nentity,variable,ts_utc,value\n")
        for ent, var, ts, v in rows:
            f.write(f"{ent},{var},{ts},{v}\n")
    return p


class Years(unittest.TestCase):
    def test_a_year_after_2026_is_carried(self):
        with tempfile.TemporaryDirectory() as d:
            p = table(d, [("eia930:CISO", "intensity_demand", "2026-12-31T08:00:00Z", "201.24"),
                          ("eia930:CISO", "intensity_demand", "2027-01-01T08:00:00Z", "210.06"),
                          ("eia930:CISO", "intensity_demand", "2027-01-01T10:00:00Z", "190.0"),
                          ("eia930:CISO", "intensity_generation", "2027-01-01T11:00:00Z", "1.0"),
                          ("eia930:ERCO", "intensity_demand", "2027-01-01T11:00:00Z", "300.0")])
            h = sp.carbon_hourly(p, INDEX)
        self.assertEqual(list(h), ["caiso"])   # ERCOT is not in this index: no clock, no hours
        self.assertEqual(h["caiso"]["2026"], {"s": 364 * 24, "v": [201.2]})   # 31 December, hour 0 of Pacific standard time
        self.assertEqual(h["caiso"]["2027"], {"s": 0, "v": [210.1, None, 190.0]})
        self.assertEqual(sp.hourly_reach(h)["caiso"], (2027, 2, 3))


class Level(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.d = self.t.name
        self.out = os.path.join(self.d, "out")
        os.makedirs(self.out)
        self.was = {"built": "2026-11-16T11:13:24Z", "areas": {"CAMX": {"co2_tons": 1.0, "gen_mwh": 2.0}}, "hourly_table": sp.HOURLY_TABLE,
                    "hourly": {"caiso": {"2026": {"s": 8736, "v": [200.0, None, 205.5]}}}}
        with open(os.path.join(self.out, "carbon.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(self.was, f)

    def tearDown(self):
        self.t.cleanup()

    def read(self):
        with open(os.path.join(self.out, "carbon.json"), encoding="utf-8") as f:
            return json.load(f)

    def run_it(self):
        return sp.main(["--carbon-hourly", "--out-dir", self.out, "--in-dir", self.d, "--in-dir-first"])

    def test_a_newer_table_replaces_the_hours_and_nothing_else(self):
        table(self.d, [("eia930:CISO", "intensity_demand", "2026-12-31T08:00:00Z", "200.0"),
                       ("eia930:CISO", "intensity_demand", "2026-12-31T10:00:00Z", "205.5"),
                       ("eia930:CISO", "intensity_demand", "2026-12-31T11:00:00Z", "207.0")])
        self.assertEqual(self.run_it(), 0)
        now = self.read()
        self.assertEqual(now["hourly"]["caiso"]["2026"], {"s": 8736, "v": [200.0, None, 205.5, 207.0]})
        self.assertIn("hourly_built", now)
        for k in ("built", "areas", "hourly_table"):
            self.assertEqual(now[k], self.was[k], k)

    def test_a_table_older_than_the_file_is_refused(self):
        table(self.d, [("eia930:CISO", "intensity_demand", "2026-12-31T08:00:00Z", "200.0")])   # the file reaches two hours later
        self.assertEqual(self.run_it(), 1)
        self.assertEqual(self.read(), self.was)

    def test_the_same_hours_write_nothing(self):
        table(self.d, [("eia930:CISO", "intensity_demand", "2026-12-31T08:00:00Z", "200.0"),
                       ("eia930:CISO", "intensity_demand", "2026-12-31T10:00:00Z", "205.5")])
        self.assertEqual(self.run_it(), 0)
        self.assertEqual(self.read(), self.was)


class Run(unittest.TestCase):
    def test_the_nightly_run_levels_it_commits_it_and_tests_it(self):
        with open(os.path.join(ROOT, "warehouse", "run_data_machine.sh"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn("\nPAGE_PATHS+=(site/data/siting/carbon.json)", s)
        table_step = s.index("\nsoft_step dm_carbon_table \"$PYTHON\" scripts/sync.py --no-git --refresh --tables '^carbon_intensity_hourly$'\n")
        step = s.index('\nsoft_step dm_siting_carbon "$PYTHON" warehouse/derived/siting_page.py --carbon-hourly\n')
        group = s.index('\ngroup dm_test_siting_carbon "dm_siting_carbon" "tests.test_session707 tests.test_session49302_carbon_hourly" -- site/data/siting/carbon.json\n')
        self.assertLess(table_step, step)
        self.assertLess(step, group)


if __name__ == "__main__":
    unittest.main()
