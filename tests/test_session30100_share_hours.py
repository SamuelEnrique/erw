"""Session 30100 (chain 970): a machine without one of CAISO's output sources never puts a share on fewer hours over one on more.

Energy Research Warehouse (ERW). warehouse/derived/iso_curtailment_monthly.py, fuller_months; docs/methods/curtailment.md."""
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_curtailment_monthly as m  # noqa: E402
import iso_prices as ip  # noqa: E402


def share(month, hours, pct, entity="caiso:ISO"):
    return [{"entity": entity, "variable": v, "ts_utc": f"{month}-01T00:00:00Z", "value": x, "unit": u, "freq": "P1M", "geo": "US-CA"}
            for v, x, u in (("share_hours_held", hours, "count"), ("share_curtailed_pct", pct, "pct"))]


class FullerMonths(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = self.tmp.name
        rows = share("2019-11", 721.0, 3.2941) + share("2019-12", 744.0, 3.3019) + share("2019-12", 744.0, 9.9, "spp:SPP")
        held = pd.DataFrame(rows).reindex(columns=ip.SERIES_COLS).fillna("")
        with open(os.path.join(self.dir, "iso_curtailment_monthly.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("# the table as it stands\n")
            held.to_csv(f, index=False)

    def have(self, *tables):
        for t in tables:
            open(os.path.join(self.dir, t + ".csv"), "w").close()

    def written(self, made):
        said = []
        with mock.patch.object(m.shares, "build", return_value={}), mock.patch.object(m.shares, "rows", return_value=made):
            out = m.share_rows(self.dir, said.append, "2026-12-25T15:00:00Z")
        return {(r["entity"], r["ts_utc"][:7]) for r in out}, " ".join(said)

    def test_the_runner_leaves_december_2019_as_it_stands(self):
        self.have("caiso_fuel_supply")
        got, said = self.written(share("2019-11", 721.0, 3.2941) + share("2019-12", 720.0, 3.691))
        self.assertEqual(got, {("caiso:ISO", "2019-11")})
        self.assertIn("caiso:ISO 2019-12", said)

    def test_a_machine_with_every_source_writes_what_it_finds(self):
        self.have(*m.shares.CAISO_BASES[1:])
        got, said = self.written(share("2019-12", 720.0, 3.691))
        self.assertEqual(got, {("caiso:ISO", "2019-12")})
        self.assertEqual(said, "")

    def test_the_same_hours_or_more_are_written_and_spp_is_not_touched(self):
        got, _ = self.written(share("2019-12", 744.0, 3.4) + share("2020-01", 744.0, 5.1) + share("2019-12", 720.0, 9.0, "spp:SPP"))
        self.assertEqual(got, {("caiso:ISO", "2019-12"), ("caiso:ISO", "2020-01"), ("spp:SPP", "2019-12")})


if __name__ == "__main__":
    unittest.main()
