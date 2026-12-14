"""Chain 900 (session 21001): the loader reads a table's run from its header as the coverage builder does.

On 11 December 2026 the daily run's Supabase load was refused: build_coverage.py had set iso_hub_prices_history's
last_run to its daily append's run (chain 840, row FW31: "Appended: ... by warehouse/connectors/hub_history.py"),
while warehouse/supabase/load.py still read the header's first 'Retrieved:' run, eleven days older. These tests hold
the two readings to one rule.
"""
import os
import shutil
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
for p in ("warehouse", "warehouse/supabase", "warehouse/validate"):
    sys.path.insert(0, os.path.join(ROOT, p))

import load  # noqa: E402


def _builder():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "build_coverage_c900", os.path.join(ROOT, "warehouse", "metadata", "build_coverage.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


build_coverage = _builder()

HUB_HEADER = [
    "# Energy Research Warehouse (ERW): main-hub prices\n",
    "# Retrieved: 20261130T040030Z (UTC) by warehouse/connectors/hub_history.py (each ISO's pull)\n",
    "# Appended: 20261211T151439Z (UTC) by warehouse/connectors/hub_history.py append, the newest run of the daily append\n",
]
ERCOT_HEADER = [
    "# Energy Research Warehouse (ERW): ERCOT hubs, consolidated\n",
    "# Retrieved: 20261101T000000Z (UTC) by warehouse/connectors/consolidate.py\n",
    "# Members: ercot_hub_prices_history_2026, newest appended run 20261212T090000Z (UTC) by warehouse/connectors/hub_history.py\n",
]
PLAIN_HEADER = ["# a table\n", "# Retrieved: 20261002T101112Z (UTC) by x.py\n"]


class OneRule(unittest.TestCase):
    def test_the_loader_and_the_builder_read_the_same_run(self):
        for header in (HUB_HEADER, ERCOT_HEADER, PLAIN_HEADER, ["# no retrieval line\n"]):
            self.assertEqual(load.header_run(header), build_coverage.last_run(header), header)

    def test_the_append_run_is_the_later_one(self):
        self.assertEqual(load.header_run(HUB_HEADER), "2026-12-11T15:14:39Z")
        self.assertEqual(load.header_run(ERCOT_HEADER), "2026-12-12T09:00:00Z")
        self.assertEqual(load.header_run(PLAIN_HEADER), "2026-10-02T10:11:12Z")
        self.assertEqual(load.header_run([]), "")

    def test_the_regexes_are_the_builders(self):
        self.assertEqual([r.pattern for r in load.APPENDED_RUNS], [r.pattern for r in build_coverage.EXTENDED])


class TheEleventhOfDecember(unittest.TestCase):
    """The case that stopped the load: coverage at the append's run, the file's first retrieval older."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="erw900_")
        with open(os.path.join(self.tmp, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("".join(HUB_HEADER) + "entity,variable,ts_utc,value\na,v,2026-01-01T00:00:00Z,1\n")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def cov(self, last_run):
        return pd.DataFrame([{"table": "iso_hub_prices_history", "n_rows": "1", "last_run": last_run}])

    def test_a_coverage_at_the_append_run_is_not_stale(self):
        self.assertEqual(load.coverage_stale(self.cov("2026-12-11T15:14:39Z"), ["iso_hub_prices_history"], self.tmp), [])

    def test_a_coverage_at_the_retrieval_alone_is_stale(self):
        stale = load.coverage_stale(self.cov("2026-11-30T04:00:30Z"), ["iso_hub_prices_history"], self.tmp)
        self.assertEqual(len(stale), 1)
        self.assertIn("the file is from 2026-12-11T15:14:39Z", stale[0][1])


if __name__ == "__main__":
    unittest.main()
