"""Session 31020: crude_price_gap_monthly. No network, no table on disk: made-up rows in the form of the input table."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import crude_price_gap as g  # noqa: E402


def table(days=20, month="2026-09", brent=100.0, wti=90.0):
    rows = []
    for d in range(1, days + 1):
        for e, v in ((g.BRENT, brent), (g.WTI, wti)):
            rows.append(dict(entity=e, variable="spot_price", ts_utc=f"{month}-{d:02d}T00:00:00Z", value=str(v), unit="USD/bbl", retrieved_at="2026-10-05T00:00:00Z"))
    return pd.DataFrame(rows)


def values(d):
    return {(v, t[:7]): x for v, t, x, _ in g.months(d)}


class TheGap(unittest.TestCase):
    def test_a_day_with_one_price_is_not_read(self):
        d = table()
        d.loc[len(d)] = dict(entity=g.BRENT, variable="spot_price", ts_utc="2026-09-28T00:00:00Z", value="500", unit="USD/bbl", retrieved_at="2026-10-05T00:00:00Z")
        v = values(d)
        self.assertEqual((v["brent_over_wti", "2026-09"], v["brent", "2026-09"], v["days", "2026-09"]), (10.0, 100.0, 20))

    def test_the_month_under_way_is_not_written(self):
        v = values(pd.concat([table(), table(3, "2026-10")], ignore_index=True))
        self.assertEqual({m for _, m in v}, {"2026-09"})

    def test_a_thin_month_and_a_day_with_two_prices_stop_the_build(self):
        with self.assertRaises(RuntimeError):
            g.months(table(9))
        with self.assertRaises(RuntimeError):
            g.months(pd.concat([table(), table()], ignore_index=True))

    def test_the_gap_is_the_difference_of_the_two_means(self):
        d = table()
        d.loc[d["entity"] == g.WTI, "value"] = [str(80 + i) for i in range(20)]
        v = values(d)
        self.assertAlmostEqual(v["brent_over_wti", "2026-09"], v["brent", "2026-09"] - v["wti", "2026-09"], delta=0.011)


if __name__ == "__main__":
    unittest.main()
