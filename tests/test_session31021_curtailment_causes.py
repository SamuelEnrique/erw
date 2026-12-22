"""Session 31021: caiso_curtailment_causes_monthly. No network, no table on disk: made-up rows in the form of the input table."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import caiso_curtailment_causes as c  # noqa: E402


def table(months):
    rows = []
    for t, local, system, whole in months:
        for v, x in ((c.LOCAL, local), (c.SYSTEM, system), (c.WHOLE, whole)):
            rows.append(dict(entity=c.ENTITY, variable=v, ts_utc=f"{t}-01T00:00:00Z", value=str(x), unit="MWh"))
    return pd.DataFrame(rows)


def values(d):
    return {(v, t[:7]): x for v, t, x in c.shares(d)}


class TheCauses(unittest.TestCase):
    def test_the_running_share_is_weighted_and_starts_again_each_year(self):
        v = values(table([("2025-12", 50, 50, 100), ("2026-01", 10, 90, 100), ("2026-02", 300, 0, 300)]))
        self.assertEqual((v["solar_local_share_pct", "2026-01"], v["solar_local_share_ytd_pct", "2026-02"]), (10.0, 77.5))
        self.assertNotIn(("solar_local_share_ytd_pct", "2025-12"), v)      # its year is not held from January

    def test_a_month_with_no_cause_has_no_row_and_no_running_share_after_it(self):
        v = values(table([("2022-01", 0, 0, 500), ("2022-02", 80, 20, 100)]))
        self.assertEqual(set(v), {("solar_local_share_pct", "2022-02")})

    def test_causes_that_do_not_add_up_stop_the_build(self):
        with self.assertRaises(RuntimeError):
            c.shares(table([("2026-01", 10, 10, 100)]))


if __name__ == "__main__":
    unittest.main()
