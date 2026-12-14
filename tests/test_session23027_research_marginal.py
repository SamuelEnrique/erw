"""Chain 910 (session 23027): the one reader of the marginal CO2 rate for the Research answers
(warehouse/analysis/research/research_marginal.py).

An hour's marginal rate is the mean of 2023's hours with the same month and the same local standard hour in EPA AVERT's
hourly table (the decision record's rule, docs/methods/battery_carbon.md section 7). Pinned on a table MADE UP here and
written into a temporary folder (every rate is invented: a pattern, not data): the 288 cells against arithmetic done in
the test, the local standard hour of each region (UTC-6 in Texas, UTC-8 in California), an hour of another year given
its cell, and the refusals by name: a grid with no AVERT region held, a table that is not on the machine, a region with
a cell missing. No model is called and no real table is read.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import research_marginal as rm  # noqa: E402
from research_common import NoData  # noqa: E402

READ = "2024-04-04T04:04:04Z"
OFFSET = {"avert:texas": 6, "avert:california": 8}      # UTC hour = local standard hour + this


def made_up(entity, month, hour, day):
    """A made-up rate for one local standard hour: its cell's level plus the day of the month, so a cell's mean is known."""
    return (500 if entity == "avert:texas" else 300) + 10 * month + hour + day


def write(folder, skip=None):
    with open(os.path.join(folder, rm.TABLE + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): hourly marginal rates\n# Retrieved: 20240404T040404Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,retrieved_at\n")
        for entity, off in OFFSET.items():
            t = dt.datetime(2023, 1, 1)
            while t.year == 2023:
                if skip != (entity, t.month, t.hour):
                    utc = t + dt.timedelta(hours=off)
                    f.write(f"{entity},{rm.VARIABLE},{utc.strftime('%Y-%m-%dT%H:00:00Z')},{made_up(entity, t.month, t.hour, t.day)},{READ}\n")
                    if t.day == 1 and t.hour == 0:      # a row of another variable, never read
                        f.write(f"{entity},some_other_rate,{utc.strftime('%Y-%m-%dT%H:00:00Z')},99999,{READ}\n")
                t += dt.timedelta(hours=1)


def mean_day(month):
    days = (dt.date(2023 + month // 12, month % 12 + 1, 1) - dt.date(2023, month, 1)).days
    return (days + 1) / 2


class TheProfile(unittest.TestCase):
    def setUp(self):
        rm._cache.clear()

    def test_the_288_cells_are_the_means_of_the_local_standard_hours(self):
        with tempfile.TemporaryDirectory() as folder:
            write(folder)
            for grid, entity in (("ERCOT", "avert:texas"), ("CAISO", "avert:california")):
                cells, read, lo, hi = rm.profile(grid, folder)
                self.assertEqual(len(cells), 288)
                self.assertEqual(read, READ)
                self.assertEqual((lo, hi), (28, 31))
                for (m, h) in ((1, 0), (2, 13), (7, 19), (12, 23)):
                    self.assertAlmostEqual(cells[(m, h)], made_up(entity, m, h, 0) + mean_day(m), places=9)

    def test_an_hour_of_another_year_is_given_its_month_and_local_hour(self):
        with tempfile.TemporaryDirectory() as folder:
            write(folder)
            # 2025-07-04T01:00Z is 19:00 on 3 July in Texas (UTC-6) and 17:00 on 3 July in California (UTC-8)
            hours = ["2025-07-04T01:00:00Z", "2025-01-01T05:00:00Z"]
            tx, read = rm.rates("ERCOT", hours, folder)
            ca, _ = rm.rates("CAISO", hours, folder)
            self.assertEqual(list(tx.index), hours)
            self.assertAlmostEqual(tx[hours[0]], made_up("avert:texas", 7, 19, 0) + mean_day(7), places=9)
            self.assertAlmostEqual(ca[hours[0]], made_up("avert:california", 7, 17, 0) + mean_day(7), places=9)
            # 05:00Z on 1 January is 23:00 on 31 December in Texas and 21:00 on 31 December in California
            self.assertAlmostEqual(tx[hours[1]], made_up("avert:texas", 12, 23, 0) + mean_day(12), places=9)
            self.assertAlmostEqual(ca[hours[1]], made_up("avert:california", 12, 21, 0) + mean_day(12), places=9)
            self.assertEqual(read, READ)


class TheRefusals(unittest.TestCase):
    def setUp(self):
        rm._cache.clear()

    def test_a_grid_with_no_region_held_is_refused_by_name(self):
        with tempfile.TemporaryDirectory() as folder:
            write(folder)
            for grid in ("SPP", "PJM", "MISO"):
                with self.assertRaises(NoData) as e:
                    rm.rates(grid, ["2025-07-04T01:00:00Z"], folder)
                self.assertIn(grid, str(e.exception))
                self.assertIn("Texas (ERCOT) and California (CAISO) only", str(e.exception))

    def test_a_table_not_on_the_machine_is_refused_with_its_name(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(NoData) as e:
                rm.profile("ERCOT", folder)
            self.assertIn(rm.TABLE, str(e.exception))

    def test_a_region_with_a_cell_missing_gives_no_rate(self):
        with tempfile.TemporaryDirectory() as folder:
            write(folder, skip=("avert:california", 3, 12))
            with self.assertRaises(NoData) as e:
                rm.profile("CAISO", folder)
            self.assertIn("287 of the 288", str(e.exception))
            self.assertEqual(len(rm.profile("ERCOT", folder)[0]), 288)      # the other region is whole


class TheWords(unittest.TestCase):
    def test_a_question_asks_for_the_marginal_rate_by_the_word_or_by_both_rates(self):
        for q in ("How many tons at the marginal rate?", "tons of CO2 at the average rate and at the marginal rate", "at both rates",
                  "What is the marginal-rate figure?"):
            self.assertTrue(rm.asked(q), q)
        for q in ("How many tons of CO2 at the grid's average rate?", "What did a flat load pay?", ""):
            self.assertFalse(rm.asked(q), q)

    def test_no_em_dash_in_the_module(self):
        with open(os.path.join(ROOT, "warehouse", "analysis", "research", "research_marginal.py"), encoding="utf-8") as f:
            self.assertNotIn(chr(0x2014), f.read())


if __name__ == "__main__":
    unittest.main()
