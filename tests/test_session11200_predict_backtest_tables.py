"""Session 11200 (chain 760, part D): the forecast's backtests as tables (predict data requests 3, 5 and 17).

Made-up backtest files in run.py's chosen shape (the method in the variable): the table keeps the last 730 days before
the newest hour, one row a place, variable and hour, the making time as vintage; a file in the old shape (one variable
for two methods, so keys repeat) is refused. No warehouse table is read.
"""
import os
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "predict"))
import predict_backtest_tables as pbt  # noqa: E402

HEAD = "# a made-up backtest file\n"
COLS = "entity,variable,ts_utc,value,unit,freq,source,x_place,x_method,x_made_utc,x_horizon_days,x_lo,x_hi,x_kind\n"


def rows(variable, method, hours):
    ts = pd.date_range("2024-01-01", periods=hours, freq="h", tz="UTC")
    return "".join(f"eia930:TEX,{variable},{t:%Y-%m-%dT%H:%M:%SZ},{1000 + i},MW,PT1H,erw:predict,region-tex,{method},"
                   f"{(t - pd.Timedelta(hours=10)):%Y-%m-%dT%H:%M:%SZ},2,900,1100,backtest\n" for i, t in enumerate(ts))


class TheBacktestTables(unittest.TestCase):
    def frame(self, text):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8", newline="") as fh:
            fh.write(text)
        try:
            return pbt.read_file(fh.name)
        finally:
            os.remove(fh.name)

    def test_the_chosen_shape_is_kept_to_730_days(self):
        hours = 800 * 24
        f = self.frame(HEAD + COLS + rows("demand_forecast_regression_mw", "regression", hours)
                       + rows("demand_forecast_regression_recent_mw", "regression_recent", hours))
        t, cut = pbt.table([f], "demand", "2026-11-29T05:00:00Z")
        self.assertEqual(len(t), 2 * 730 * 24)
        self.assertTrue((t.ts_utc > cut).all())
        self.assertEqual(t.ts_utc.max(), f.ts_utc.max())
        self.assertFalse(t.duplicated(["entity", "variable", "ts_utc"]).any())
        self.assertTrue((t.vintage < t.ts_utc).all())                       # made before the hour it forecasts
        self.assertEqual(list(t.columns), pbt.COLS)

    def test_the_old_shape_is_refused(self):
        f = self.frame(HEAD + COLS + rows("demand_forecast_mw", "regression", 48) + rows("demand_forecast_mw", "regression_recent", 48))
        with self.assertRaises(ValueError):
            pbt.table([f], "demand", "2026-11-29T05:00:00Z")

    def test_a_row_without_its_figure_is_refused(self):
        text = HEAD + COLS + rows("demand_forecast_regression_mw", "regression", 24)
        f = self.frame(text.replace(",1003,", ",,", 1))
        with self.assertRaises(ValueError):
            pbt.table([f], "demand", "2026-11-29T05:00:00Z")


if __name__ == "__main__":
    unittest.main()
