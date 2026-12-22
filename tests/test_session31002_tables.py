"""Session 31002: wood pellet export and production tonnage, two additions to session 558's connector. No network: records in
the form EIA's API v2 gives them (the January 2016 and May 2026 records), and a stand-in for the API for the whole run.
"""

import csv
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "validate"))
import eia_wood_pellets as W  # noqa: E402
import erw_validate as V  # noqa: E402

EXPORT = {"period": "2026-05", "quantity": "808518", "average-price": "205.71", "quantity-units": "tons", "average-price-units": "USD per ton"}
EARLIER = {"period": "2026-03", "quantity": "740367", "average-price": "207.3", "quantity-units": "tons", "average-price-units": "USD per ton"}
MADE = {"period": "2026-05", "fuelTypeId": "WPU", "fuelTypeDescription": "Wood Pellets Utility", "region": "SOUTH", "production": "803636",
        "production-units": "tons"}


class Answer:
    status_code = 200

    def __init__(self, url, data, total=None):
        self.url, self.data, self.total = url, data, len(data) if total is None else total

    def raise_for_status(self):
        pass

    def json(self):
        return {"response": {"total": str(self.total), "data": self.data}}


class TheRows(unittest.TestCase):
    def test_the_export_quantity_beside_the_price(self):
        t = W.rows("export-sales-and-price", [EXPORT], "u", "r").set_index("variable")
        self.assertEqual(set(t["entity"]), {"eia_wood_pellets:export:US"})
        self.assertEqual((t.loc["export_quantity", "value"], t.loc["export_quantity", "unit"]), (808518.0, "short_ton"))
        self.assertEqual((t.loc["export_price", "value"], t.loc["export_price", "unit"]), (205.71, "USD/short_ton"))

    def test_production_is_keyed_by_region_and_fuel(self):
        t = W.rows("production-by-region", [MADE, dict(MADE, fuelTypeId="WPPS", production="13792")], "u", "r")
        self.assertEqual(list(t["entity"]), ["eia_wood_pellets:production:SOUTH:WPU", "eia_wood_pellets:production:SOUTH:WPPS"])
        self.assertEqual((t["variable"][0], t["value"][0], t["unit"][0], t["node"][0]), ("production", 803636.0, "short_ton", "SOUTH, Wood Pellets Utility"))

    def test_a_zero_is_kept_and_a_withheld_figure_is_not(self):
        t = W.rows("production-by-region", [dict(MADE, production="0"), dict(MADE, region="WEST", production="W")], "u", "r")
        self.assertEqual(list(t["value"]), [0.0])

    def test_stops(self):
        for route, rec in (("export-sales-and-price", dict(EXPORT, **{"quantity-units": "metric tons"})),
                           ("production-by-region", dict(MADE, fuelTypeId="")), ("production-by-region", dict(MADE, region=None))):
            with self.assertRaises(RuntimeError):
                W.rows(route, [rec], "u", "r")
        with self.assertRaises(RuntimeError):
            W.rows("production-by-region", [MADE, MADE], "u", "r")

    def test_the_gap_is_named(self):
        t = W.rows("export-sales-and-price", [EARLIER, EXPORT], "u", "r")
        self.assertEqual(W.gap_note(t), "EIA lists no export quantity for 1 month (2026-04).")


class TheRun(unittest.TestCase):
    """The whole connector over a stand-in for the API, in a folder of its own."""

    def run_it(self, short=False):
        kept = {k: getattr(W.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
        data = {"export-sales-and-price": [EARLIER, EXPORT], "production-by-region": [MADE]}

        def get(url, timeout=None):
            route = url.split("densified-biomass/")[1].split("/")[0]
            d = data.get(route, [])
            return Answer(url, d, len(d) + 1 if short and d else None)

        with tempfile.TemporaryDirectory() as tmp:
            try:
                W.ip.RAW_DIR = os.path.join(tmp, "raw")
                with mock.patch.dict(os.environ, {"EIA_API_KEY": "test-key", "ERW_LOCK_EXEMPT": "1"}), \
                        mock.patch.object(W.requests, "get", get), mock.patch.object(W.time, "sleep"), \
                        mock.patch.object(W, "from_report", lambda s, old, log, **k: (s.iloc[:0], (0, 0, "2026-05"))):      # session 31014 has its own tests
                    code = W.main(["--fresh", "--out-dir", os.path.join(tmp, "out")])
                path = os.path.join(tmp, "out", W.NAME + ".csv")
                if not os.path.exists(path):
                    return code, None, None
                with open(path, encoding="utf-8") as h:
                    lines = h.read().splitlines()
                return code, [x for x in lines if x.startswith("#")], list(csv.DictReader(x for x in lines if not x.startswith("#")))
            finally:
                for k, v in kept.items():
                    setattr(W.ip, k, v)

    def test_a_table_is_written(self):
        code, head, rows = self.run_it()
        self.assertEqual((code, len(rows)), (0, 5))
        text = "\n".join(head)
        self.assertIn("not a customs count", text)
        self.assertIn("(2026-04)", text)
        self.assertNotIn("test-key", text + str(rows))
        self.assertTrue(all(r["unit"] in V.UNITS for r in rows))

    def test_a_short_read_writes_nothing(self):
        code, head, _ = self.run_it(short=True)
        self.assertEqual((code, head), (1, None))


class TheFiles(unittest.TestCase):
    def test_no_em_dash(self):
        for f in ("warehouse/connectors/eia_wood_pellets.py", "tests/test_session31002_tables.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                self.assertNotIn(chr(0x2014), h.read(), f)


if __name__ == "__main__":
    unittest.main()
