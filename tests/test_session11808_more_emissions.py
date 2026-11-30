"""Session 11808 (chain 790, data request 111): EIA-930's hourly CO2 of the authorities outside the markets and of EIA's
13 regions has a table of its own, and a place's intensity rests on possible hours only."""
import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import siting_regions as sr  # noqa: E402


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheTable(unittest.TestCase):
    def test_more_writes_its_own_table_with_the_core_pair(self):
        c = src("warehouse", "connectors", "eia930_emissions.py")
        self.assertIn('MORE_NAME = "eia930_more_emissions"', c)
        self.assertIn('NAME = MORE_NAME if args.more else "eia930_all_emissions"', c)
        self.assertIn("list(GROUPS[0] if args.more else COLUMNS.values())", c)

    def test_the_daily_run_neither_restores_nor_loads_it(self):
        self.assertNotIn("eia930_more_emissions", src("warehouse", "redivis", "config.yaml"))
        self.assertNotIn("eia930_more_emissions", src("warehouse", "run_daily.sh"))
        self.assertIn("  - eia930_more_emissions\n", src("warehouse", "supabase", "live_set.yaml").split("catalogue_hold:")[1])

    def test_the_weekly_step_writes_it(self):
        sh = src("warehouse", "run_data_machine.sh")
        self.assertIn("eia930_emissions.py --more --days 14", sh)
        self.assertIn("table_stores.py eia930_more_emissions --no-redivis", sh)
        self.assertNotIn("table_stores.py eia930_all_emissions", sh)


class TheHours(unittest.TestCase):
    def test_an_impossible_hour_is_left_out(self):
        j = pd.DataFrame({"ts_utc": ["a", "b", "c", "d", "e"], "co2": [5000.0, 715055.0, -10.0, 1.0, 20000.0], "v": [14000.0, 15000.0, 100.0, 0.0, 10000.0]})
        k = sr.possible_intensity(j)
        self.assertEqual(list(k.ts_utc), ["a", "e"])                       # 357 and exactly 2,000 kg per MWh
        self.assertAlmostEqual(k.kg.iloc[0], 5000 * 1000 / 14000)

    def test_the_builder_reads_the_new_table(self):
        b = src("warehouse", "derived", "siting_regions.py")
        self.assertIn('read("eia930_more_emissions"', b)
        self.assertNotIn('read("eia930_all_emissions"', b)


if __name__ == "__main__":
    unittest.main()
