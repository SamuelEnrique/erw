"""Session 30096 (chain 970): the catalog a runner reads offers what the rules of warehouse/thesis/series.py offer, and no more.

The file is written by hand on the data machine (build_catalog_file). Written on 4 December 2026, it still offered 29 series that
chain 825 had withdrawn (years to operation, the durations' megawatts: they disagree with Berkeley Lab's published median)."""
import csv
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import series as sr  # noqa: E402


class TheFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = sr.file_catalog()
        with open(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv"), encoding="utf-8", newline="") as f:
            cls.coverage = {r["table"]: r for r in csv.DictReader(f)}

    def test_no_variable_the_rules_leave_out(self):
        out = sorted({(r["table"], r["variable"]) for r in self.rows
                      if isinstance(sr.DERIVED_OK.get(r["table"]), dict) and r["variable"] not in sr.DERIVED_OK[r["table"]]})
        self.assertEqual(out, [], "write the file again: series.build_catalog_file(<the data machine's tables>)")

    def test_every_table_is_public(self):
        tables = {r["table"] for r in self.rows}
        self.assertGreater(len(tables), 100)
        self.assertEqual(sorted(t for t in tables if self.coverage.get(t, {}).get("license") != "public"), [])


if __name__ == "__main__":
    unittest.main()
