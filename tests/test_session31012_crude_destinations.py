"""Session 31012: US crude oil exports a month, in all and to seven countries, offered to a report by their titles, and no
other product or place of the two tables. No network: tables of made-up figures in a temporary folder.

    python -m unittest tests.test_session31012_crude_destinations -v
"""

import csv
import importlib.util
import os
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
spec = importlib.util.spec_from_file_location("erw_series_for_31012", os.path.join(ROOT, "warehouse", "thesis", "series.py"))
SR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SR)

DEST, SND = "eia_petroleum_exports_by_destination", "eia_petroleum_snd_monthly"
TITLES = {
    f"erw:{SND}|eia_petroleum_snd:MCREXUS2|exports_per_day": "US exports of crude oil, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NNL:EPC0|exports_per_day": "US crude oil exported to the Netherlands, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NKS:EPC0|exports_per_day": "US crude oil exported to South Korea, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NJA:EPC0|exports_per_day": "US crude oil exported to Japan, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NIN:EPC0|exports_per_day": "US crude oil exported to India, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NUK:EPC0|exports_per_day": "US crude oil exported to the United Kingdom, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NCH:EPC0|exports_per_day": "US crude oil exported to China, monthly (EIA)",
    f"erw:{DEST}|eia_petroleum_exports:NUS-NCA:EPC0|exports_per_day": "US crude oil exported to Canada, monthly (EIA)",
}
COUNTRIES = ("NNL", "NKS", "NJA", "NIN", "NUK", "NCH", "NCA")
PRODUCTS = ("EPC0", "EPP0", "EPD0", "EPM0F", "EPJK", "EPLLPA", "EPPR", "EPLLEA", "EPPC")
MONTHS = [f"2025-{m:02d}" for m in range(1, 13)] + [f"2026-{m:02d}" for m in range(1, 10)]


def write(folder, table, series, skip=()):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="") as f:
        f.write("# A table made up for this test\n# Retrieved: 20261222T000000Z (UTC)\n")
        w = csv.writer(f)
        w.writerow(["entity", "variable", "ts_utc", "value", "unit", "freq"])
        for ent, var, unit in series:
            for i, m in enumerate(MONTHS):
                if (ent, m) not in skip:
                    w.writerow([ent, var, f"{m}-01T00:00:00Z", 100.0 + i, unit, "P1M"])


def both(var):
    return ((var, "kbbl"), (var + "_per_day", "kbbl/d"))


class Offered(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        d = cls.tmp.name
        china = "eia_petroleum_exports:NUS-NCH:EPC0"
        write(d, DEST, [(f"eia_petroleum_exports:NUS-{c}:{p}", v, u) for c in COUNTRIES + ("NFR", "Z00") for p in PRODUCTS for v, u in both("exports")],
              skip={(china, m) for m in MONTHS if m > "2026-02"})
        write(d, SND, [("eia_petroleum_snd:MCREXUS2", "exports_per_day", "kbbl/d"), ("eia_petroleum_snd:MCREXUS1", "exports", "kbbl"),
                       ("eia_petroleum_snd:MCREXP32", "exports_per_day", "kbbl/d"), ("eia_petroleum_snd:MDIEXUS2", "exports_per_day", "kbbl/d"),
                       ("eia_petroleum_snd:MCRFPUS2", "field_production_per_day", "kbbl/d")])
        with mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": d}):
            cls.cat = [e for e in SR.warehouse_catalog(d) if e["table"] in (DEST, SND)]

    def test_these_eight_are_offered_with_their_titles_and_nothing_else(self):
        self.assertEqual({e["id"]: e["title"] for e in self.cat}, TITLES)
        self.assertEqual(len(self.cat), len(TITLES))
        self.assertEqual({(e["unit"], e["freq"]) for e in self.cat}, {("kbbl/d", "P1M")})

    def test_no_other_product_of_the_destination_table_is_offered(self):
        self.assertEqual({e["entity"].rsplit(":", 1)[1] for e in self.cat if e["table"] == DEST}, {"EPC0"})
        self.assertEqual({x.rsplit(":", 1)[1] for x in SR.ENTITY_ONLY[DEST]}, {"EPC0"})

    def test_a_series_is_pulled_as_the_table_gives_it(self):
        by = {e["id"]: e for e in self.cat}
        with mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": self.tmp.name}):
            japan = SR.pull(by[f"erw:{DEST}|eia_petroleum_exports:NUS-NJA:EPC0|exports_per_day"], None, table_dir=self.tmp.name)
            china = SR.pull(by[f"erw:{DEST}|eia_petroleum_exports:NUS-NCH:EPC0|exports_per_day"], None, table_dir=self.tmp.name)
        self.assertEqual((japan["title"], japan["points"][-1]), ("US crude oil exported to Japan, monthly (EIA)", ["2026-09-01", 120.0]))
        self.assertEqual(china["points"][-1], ["2026-02-01", 113.0])      # a month EIA lists no record for is not written as a zero


class TheFiles(unittest.TestCase):
    def test_no_long_dash(self):
        for f in ("warehouse/thesis/series.py", "tests/test_session31012_crude_destinations.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                self.assertNotIn(chr(0x2014), h.read(), f)


if __name__ == "__main__":
    unittest.main()
