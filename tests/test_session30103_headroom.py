"""Session 30103: each grid's peak and capacity on the All grids tab and the datacenter tracker stay level with the table.

The refresh of 25 December 2026 brought grid_peak_vs_capacity from August's generator list to November's. The two pages
read it through site/data/siting/headroom.json, which no schedule built, so they went on drawing August. The night now
levels that one key (warehouse/derived/siting_page.py --peak-capacity). The rows here are made up; the last class reads
the file the site ships, and is the night's own check of it."""
import contextlib
import io
import json
import math
import os
import re
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import siting_page as sp  # noqa: E402

GRIDS = {"ercot", "caiso", "nyiso", "isone", "spp", "miso", "pjm"}
STATS = ("peak_demand_mw", "capacity_mw", "capacity_over_peak_pct", "capacity_solar_mw", "capacity_wind_mw", "capacity_storage_mw")


def table(folder, rows, vintage="2026-11"):
    with open(os.path.join(folder, "grid_peak_vs_capacity.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# made up for a test\nentity,variable,ts_utc,value,x_vintage,x_states,x_split_states\n")
        for grid, figures in rows.items():
            for stat, v in zip(STATS, figures):
                f.write(f"grid_peak_vs_capacity:{grid},{stat},2025-01-01T00:00:00Z,{v},{vintage},TX,\n")


def shipped(folder, **more):
    old = {"built": "2026-10-22T15:24:13Z", "vintage": "2026-08", "planned": {"ercot": {"construction_mw": 1.5}},
           "peak_capacity": {"ercot": {"year": 2025, "peak_mw": 100.0, "capacity_mw": 150.0, "over_peak_pct": 50.0, "list": "2026-08"}}, **more}
    p = os.path.join(folder, "headroom.json")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(old, f)
    return p, old


def level(folder):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = sp.main(["--peak-capacity", "--in-dir", folder, "--in-dir-first", "--out-dir", folder])
    return rc, out.getvalue() + err.getvalue()


class OnlyThePeaksAndCapacitiesMove(unittest.TestCase):
    def test_the_table_s_figures_replace_the_file_s_and_nothing_else_does(self):
        with tempfile.TemporaryDirectory() as d:
            table(d, {"ercot": (100.0, 180.0, 80.0, 30.0, 40.0, 10.0)})
            p, old = shipped(d)
            self.assertEqual(level(d)[0], 0)
            with open(p, encoding="utf-8") as f:
                new = json.load(f)
            self.assertEqual((new["peak_capacity"]["ercot"]["capacity_mw"], new["peak_capacity"]["ercot"]["list"]), (180.0, "2026-11"))
            self.assertEqual({k: v for k, v in new.items() if k != "peak_capacity"}, {k: v for k, v in old.items() if k != "peak_capacity"})
            self.assertEqual(sorted(os.listdir(d)), ["grid_peak_vs_capacity.csv", "headroom.json"])       # no other file is built

    def test_the_same_figures_leave_the_file_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as d:
            table(d, {"ercot": (100.0, 180.0, 80.0, 30.0, 40.0, 10.0)})
            p, _ = shipped(d)
            level(d)
            with open(p, "rb") as f:
                once = f.read()
            self.assertIn("the same content", level(d)[1])
            with open(p, "rb") as f:
                self.assertEqual(f.read(), once)

    def test_a_table_that_lost_a_grid_changes_nothing_and_says_so(self):
        with tempfile.TemporaryDirectory() as d:
            table(d, {"caiso": (100.0, 180.0, 80.0, 30.0, 40.0, 10.0)})
            p, old = shipped(d)
            rc, said = level(d)
            self.assertEqual(rc, 1)
            self.assertIn("no longer holds ercot", said)
            with open(p, encoding="utf-8") as f:
                self.assertEqual(json.load(f), old)


class TheNight(unittest.TestCase):
    def test_builds_it_after_the_refresh_checks_it_and_commits_it(self):
        with open(os.path.join(ROOT, "warehouse", "run_data_machine.sh"), encoding="utf-8") as f:
            s = f.read()
        step = s.index('\nsoft_step dm_siting_headroom "$PYTHON" warehouse/derived/siting_page.py --peak-capacity\n')
        self.assertLess(s.index("\n. warehouse/run_data_machine_tables.sh"), step)                        # dm_refresh_due is in that file
        self.assertLess(step, s.index('\ngroup dm_test_siting_headroom "dm_siting_headroom" "tests.test_session30103_headroom" -- site/data/siting/headroom.json\n'))
        self.assertRegex(s, r"(?m)^PAGE_PATHS\+=\(site/data/siting/headroom\.json\)")


class TheFileTheSiteShips(unittest.TestCase):
    def test_every_grid_has_its_figures_and_the_percentage_follows_from_them(self):
        with open(os.path.join(ROOT, "site", "data", "siting", "headroom.json"), encoding="utf-8") as f:
            pc = json.load(f)["peak_capacity"]
        self.assertEqual(set(pc), GRIDS)
        for g, v in pc.items():
            with self.subTest(g):
                for k in ("peak_mw", "capacity_mw", "over_peak_pct", "solar_mw", "wind_mw", "storage_mw"):
                    self.assertTrue(isinstance(v[k], (int, float)) and math.isfinite(v[k]), (k, v[k]))
                self.assertGreater(v["capacity_mw"], v["peak_mw"])
                self.assertAlmostEqual(100 * (v["capacity_mw"] / v["peak_mw"] - 1), v["over_peak_pct"], delta=0.01)
                self.assertTrue(re.fullmatch(r"20\d\d-\d\d", v["list"]), v["list"])


if __name__ == "__main__":
    unittest.main()
