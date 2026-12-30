"""Chain 997, session 41103: EIA's API repeats an earlier price on some days the New York exchange was closed; such a day has no row."""
import csv
import os
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia_fuels as ef  # noqa: E402
import iso_prices as ip  # noqa: E402

DIRS = ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")


def read(path):
    with open(path, encoding="utf-8") as f:
        return {(r["entity"], r["variable"], r["ts_utc"]): r for r in csv.DictReader(x for x in f if x[0] != "#")}


class InAFolder(unittest.TestCase):
    def setUp(self):
        self.kept = {k: getattr(ip, k) for k in DIRS}
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(lambda: [setattr(ip, k, v) for k, v in self.kept.items()])
        ip.set_out_dir(self.tmp.name)
        self.log = lambda *a: self.said.append(" ".join(map(str, a)))
        self.said = []


def day(entity, d, red, man, eco, total):
    vals = {"curtailed_wind_redispatch_mwh": red, "curtailed_wind_manual_mwh": man, "curtailed_wind_economic_mwh": eco, "curtailed_wind_mwh": total,
            "curtailed_solar_redispatch_mwh": 0.0, "curtailed_solar_manual_mwh": 0.0, "curtailed_solar_economic_mwh": 0.0, "curtailed_solar_mwh": 0.0}
    return [dict(zip(ip.SERIES_COLS, [entity, v, f"{d}T00:00:00Z", x, "MWh", "P1D", "", "", "", "spp:ver_curtailments", "https://spp/" + d, "2026-09-27T08:42:33Z", ""]))
            for v, x in vals.items()]


class ClosedDays(InAFolder):
    def test_the_days(self):
        w = ef.closed_days("eia:wti_cushing", "2026-12-31")
        for d in ("2026-09-07", "2026-07-03", "2019-12-25", "2026-04-03", "2022-06-20", "2026-11-26"):
            self.assertIn(d, w)
        for d in ("2026-11-11", "2026-10-12", "2026-09-08", "2021-06-18", "1997-01-20", "2021-12-31"):
            self.assertNotIn(d, w)
        self.assertNotIn("2016-09-05", ef.closed_days("eia:henry_hub", "2026-12-31"))  # EIA's page prints it
        self.assertEqual(ef.closed_days("eia:brent", "2026-12-31"), set())

    def frame(self, days, unit="$/BBL"):
        return pd.DataFrame([dict(period=d, value=v, units=unit, _url="u", _retrieved="2026-12-24T00:00:00Z") for d, v in days])

    def test_labor_day_is_not_written_and_veterans_day_is(self):
        s, empty = ef.shape("eia:wti_cushing", self.frame([("2026-09-04", "92.69"), ("2026-09-07", "92.69"), ("2026-09-08", "94.21"), ("2026-11-10", "89.62"), ("2026-11-11", "89.62")]), self.log)
        self.assertEqual([t[:10] for t in s["ts_utc"]], ["2026-09-04", "2026-09-08", "2026-11-10", "2026-11-11"])
        self.assertEqual(empty, 0)
        self.assertTrue(any("2026-09-07" in x and "closed" in x for x in self.said))
        b, _ = ef.shape("eia:brent", self.frame([("2026-09-04", "102.24"), ("2026-09-07", "104.47")]), self.log)
        self.assertEqual(len(b), 2)

    def test_a_held_row_leaves_the_table_and_nothing_else_does(self):
        old, _ = ef.shape("eia:wti_cushing", self.frame([("2026-09-04", "92.69"), ("2026-09-08", "94.21")]), self.log)
        labor = old.iloc[[0]].assign(ts_utc="2026-09-07T00:00:00Z")
        only_here = old.iloc[[0]].assign(ts_utc="2020-01-06T00:00:00Z")  # a day EIA no longer gives stays
        ip.write_csv(pd.concat([old, labor, only_here]), "t", ["h"], self.log)
        gone = {("eia:wti_cushing", "spot_price", "2026-09-07T00:00:00Z")}
        ip.write_csv(old, "t", ["h"], self.log, gone=gone)
        self.assertEqual(sorted(k[2][:10] for k in read(os.path.join(self.tmp.name, "t.csv"))), ["2020-01-06", "2026-09-04", "2026-09-08"])

    def test_without_gone_no_row_leaves(self):
        old, _ = ef.shape("eia:wti_cushing", self.frame([("2026-09-04", "92.69"), ("2026-09-08", "94.21")]), self.log)
        ip.write_csv(old, "t", ["h"], self.log)
        ip.write_csv(old.iloc[[0]], "t", ["h"], self.log)
        self.assertEqual(len(read(os.path.join(self.tmp.name, "t.csv"))), 2)


if __name__ == "__main__":
    unittest.main()
