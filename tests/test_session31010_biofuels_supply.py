"""Session 31010: eia_biofuels_supply_monthly, and its four series offered to a report. No network: records in the form EIA's
API v2 gives them, a stand-in for the API for the whole run, figures made up for the test except where a comment says so.

    python -m unittest tests.test_session31010_biofuels_supply -v
"""

import csv
import importlib.util
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "validate"))
import eia_biofuels_supply as W  # noqa: E402
import erw_validate as V  # noqa: E402

spec = importlib.util.spec_from_file_location("erw_series_for_31010", os.path.join(ROOT, "warehouse", "thesis", "series.py"))
SR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SR)

BIO, RD, BIO_IN, RD_IN = W.SERIES


def rec(sid, month, value, **over):
    _, product, name = W.SERIES[sid]
    return dict({"period": month, "series": sid, "product-name": product, "series-description": name, "units": "MBBL", "value": value}, **over)


def months(n, year=2026):
    return [f"{year}-{m:02d}" for m in range(1, n + 1)]


GOOD = ([rec(BIO, m, str(100 + i)) for i, m in enumerate(months(12, 2025) + months(9))]
        + [rec(RD, m, str(500 + i)) for i, m in enumerate(months(12, 2025) + months(9))]
        + [rec(BIO_IN, m, "7") for m in months(12, 2025) + months(9) if m != "2026-04"]
        + [rec(RD_IN, m, "9") for m in months(12, 2025) + months(3)])


class Answer:
    status_code = 200

    def __init__(self, url, data, total):
        self.url, self.data, self.total = url, data, total

    def raise_for_status(self):
        pass

    def json(self):
        return {"response": {"total": str(self.total), "data": self.data}}


def run_it(folder, data, total=None):
    """The whole connector over a stand-in for the API: (exit code, header lines, rows, the requests' headers)."""
    kept = {k: getattr(W.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
    seen = []

    def get(url, headers=None, timeout=None):
        seen.append((url, headers))
        return Answer(url, data, len(data) if total is None else total)

    try:
        W.ip.RAW_DIR = os.path.join(folder, "raw")
        with mock.patch.dict(os.environ, {"EIA_API_KEY": "test-key", "ERW_LOCK_EXEMPT": "1"}), \
                mock.patch.object(W.requests, "get", get), mock.patch.object(W.time, "sleep"):
            code = W.main(["--fresh", "--out-dir", os.path.join(folder, "out")])
        path = os.path.join(folder, "out", W.NAME + ".csv")
        if not os.path.exists(path):
            return code, None, None, seen
        with open(path, encoding="utf-8") as h:
            lines = h.read().splitlines()
        return code, [x for x in lines if x.startswith("#")], list(csv.DictReader(x for x in lines if not x.startswith("#"))), seen
    finally:
        for k, v in kept.items():
            setattr(W.ip, k, v)


class TheRows(unittest.TestCase):
    def test_eias_name_and_unit_are_kept(self):
        t = W.rows(GOOD, "u", "r")
        r = t[(t["entity"] == f"eia_biofuels_supply:{RD}") & (t["ts_utc"] == "2026-09-01T00:00:00Z")].iloc[0]
        self.assertEqual((r["variable"], r["value"], r["unit"], r["node"]),
                         ("biofuels_plant_net_production", 520.0, "kbbl", "U.S. Biofuels Plant Net Production of Renewable Diesel Fuel (Thousand Barrels)"))
        self.assertEqual(set(t.loc[t["variable"] == "imports", "entity"]), {f"eia_biofuels_supply:{BIO_IN}", f"eia_biofuels_supply:{RD_IN}"})

    def test_a_withheld_figure_has_no_row_and_a_zero_has_one(self):
        t = W.rows(GOOD + [rec(RD_IN, "2026-04", "W"), rec(RD_IN, "2026-05", None), rec(RD_IN, "2026-06", "0")], "u", "r")
        got = t[t["entity"] == f"eia_biofuels_supply:{RD_IN}"].set_index("ts_utc")["value"]
        self.assertNotIn("2026-04-01T00:00:00Z", got.index)
        self.assertNotIn("2026-05-01T00:00:00Z", got.index)
        self.assertEqual(got["2026-06-01T00:00:00Z"], 0.0)

    def test_what_is_not_as_read_stops(self):
        for bad in (rec(BIO, "2024-12", "1", units="MBBL/D"), rec(BIO, "2024-12", "1", **{"product-name": "Renewable Diesel Fuel and Other"}),
                    rec(BIO, "2024-12", "1", series="M_OTHER"), rec(BIO, "2025-01", "1")):
            with self.subTest(bad), self.assertRaises(RuntimeError):
                W.rows(GOOD + [bad], "u", "r")
        with self.assertRaises(RuntimeError):      # one of the four not in the answer
            W.rows([r for r in GOOD if r["series"] != RD_IN], "u", "r")

    def test_the_missing_months_are_named(self):
        gaps = W.missing(W.rows(GOOD, "u", "r"))
        self.assertEqual((gaps[BIO], gaps[BIO_IN]), ([], ["2026-04"]))
        self.assertEqual(gaps[RD_IN], [f"2026-0{m}" for m in range(4, 10)])
        with self.assertRaises(RuntimeError):      # a hole inside a production series
            W.missing(W.rows([r for r in GOOD if (r["series"], r["period"]) != (BIO, "2026-02")], "u", "r"))


class TheRun(unittest.TestCase):
    def test_a_table_is_written(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, rows, seen = run_it(d, GOOD)
        self.assertEqual((code, len(rows), len(seen)), (0, len(GOOD), 1))
        self.assertIn("none listed for 2026-04, 2026-05", "\n".join(head))
        self.assertNotIn("test-key", "\n".join(head) + str(rows))
        self.assertTrue(all(r["unit"] in V.UNITS for r in rows))
        self.assertTrue(seen[0][0].startswith("https://api.eia.gov/v2/petroleum/sum/snd/data/?"))
        self.assertEqual(seen[0][1], W.UA)

    def test_a_short_read_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, _, _ = run_it(d, GOOD, total=len(GOOD) + 1)
        self.assertEqual((code, head), (1, None))


class Offered(unittest.TestCase):
    KEYS = [(W.NAME, f"eia_biofuels_supply:{sid}", W.SERIES[sid][0]) for sid in W.SERIES]

    def test_each_title_says_made_or_imported_and_reads_as_a_month(self):
        for key in self.KEYS:
            t = SR.title_of(*key)
            self.assertEqual(t, SR.TITLE_WORDS[key])
            self.assertTrue(t.endswith("in the month (EIA)"), t)
            self.assertIn("US imports of" if key[2] == "imports" else "made at US biofuels plants", t)
            self.assertIn("renewable diesel" if "EPOORDO" in key[1] else "biodiesel", t)
            self.assertNotIn("_", t)

    def test_offered_and_pulled_in_words(self):
        with tempfile.TemporaryDirectory() as d:
            run_it(d, GOOD)
            over = os.path.join(d, "out")
            with mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": over}):
                cat = [e for e in SR.warehouse_catalog(over) if e["table"] == W.NAME]
                self.assertEqual({(e["table"], e["entity"], e["variable"]) for e in cat}, set(self.KEYS))
                self.assertEqual({(e["unit"], e["freq"]) for e in cat}, {("kbbl", "P1M")})
                e = next(e for e in cat if RD in e["entity"])
                s = SR.pull(e, None, table_dir=over)
                self.assertEqual((s["unit"], s["points"][-1]), ("thousand barrels", ["2026-09-01", 520.0]))
                self.assertIn("sum of January to September 2026: 4644", SR.describe(s))      # 512 to 520
                again = SR.pull(dict(e, unit=s["unit"]), None, table_dir=over)      # a saved run's entry, its unit in words
                self.assertEqual(again["points"], s["points"])
                # a series with a month missing gives no sum of the year to date
                gap = SR.pull(next(e for e in cat if BIO_IN in e["entity"]), None, table_dir=over)
                self.assertNotIn("sum of January", SR.describe(gap))


class TheFiles(unittest.TestCase):
    def test_no_em_dash(self):
        for f in ("warehouse/connectors/eia_biofuels_supply.py", "docs/methods/eia_biofuels_supply.md", "tests/test_session31010_biofuels_supply.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                self.assertNotIn(chr(0x2014), h.read(), f)


if __name__ == "__main__":
    unittest.main()
