"""Session 31013: eia_uranium_supply_annual, and two of its series offered to a report. No network: workbooks built in the form
EIA's have, a stand-in for the requests of the whole run, figures made up for the test except where a comment says so.

    python -m unittest tests.test_session31013_uranium_supply -v
"""

import csv
import importlib.util
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "validate"))
import eia_uranium_supply as W  # noqa: E402
import erw_validate as V  # noqa: E402

spec = importlib.util.spec_from_file_location("erw_series_for_31013", os.path.join(ROOT, "warehouse", "thesis", "series.py"))
SR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SR)

MADE = {2020: "W", 2021: 21, 2022: 194, 2023: 50.0, 2024: 657, 2025: 2108.521}      # EIA's own, thousand pounds
RUSSIA = {2020: 3220, 2021: 3953, 2022: 3409, 2023: 4141, 2024: 3042.63419, 2025: 3284}      # EIA's own, thousand SWU


def table3(made=None, unit="(thousand\xa0pounds\xa0U3O8)"):
    made = made or MADE
    n = len(made)
    return pd.DataFrame([["Table 3. U.S. uranium concentrate production, shipments, and sales, 2020 to 25"] + [None] * n,
                         ["Activity at U.S. mills and in-situ-leach plants"] + list(made),
                         ["Total uranium concentrate production"] + [None] * n,
                         [unit] + list(made.values()),
                         ["Total uranium concentrate shipped from U.S. mills and in-situ-leach plants"] + [None] * n,
                         [unit] + [1] * n])


def table82(last="2.11", unit="Million Pounds Uranium Oxide"):
    values = {"1949": "0.36", "1980": "43.7", "2019": "0.17", "2020": "Withheld", "2021": "0.02", "2022": "0.19", "2023": "0.05", "2024": "0.66", "2025": last}
    rows = [dict(MSN="URPRPUS", YYYYMM=y + "13", Value=v, Column_Order="1", Description="Domestic Concentrate Production", Unit=unit) for y, v in values.items()]
    return pd.DataFrame(rows + [dict(rows[0], MSN="URIMPUS", Description="Purchased Imports", Value="9")])


def table16(years, notes=("a", "b"), russia=None, us=1000, total_off=0, extra=()):
    russia = russia or RUSSIA
    n = len(years)
    foreign = [russia[y] + 2000 for y in years]
    return pd.DataFrame([["Table 16.  Purchases of enrichment services by owners and operators of U.S. civilian nuclear power reactors by origin country and year"] + [None] * n,
                         ["thousand separative work units (SWU)"] + [None] * n,
                         ["Country of enrichment service (SWU-origin)"] + list(years),
                         ["China"] + ["W"] * n,
                         ["Russia"] + [russia[y] for y in years],
                         ["United Kingdom"] + [500] * n,
                         *[list(x) for x in extra],
                         [f"Europe {notes[0]}"] + ["W"] * n,
                         [f"Other {notes[1]}"] + ["W"] * n,
                         ["Foreign total"] + foreign,
                         ["United States"] + [us] * n,
                         ["Total"] + [f + us + total_off for f in foreign],
                         ["Average price (US$ per SWU)"] + [99.5] * n])


def book(frame):
    b = io.BytesIO()
    frame.to_excel(b, header=False, index=False)
    return b.getvalue()


def files(**over):
    out = {W.URLS[W.PROD]: book(table3()), W.URLS[W.MER]: table82().to_csv(index=False).encode(),
           W.URLS[W.SWU]: book(table16(range(2021, 2026))), W.EARLIER: book(table16(range(2020, 2025), notes=("1", "2")))}
    out.update({{"made": W.URLS[W.PROD], "mer": W.URLS[W.MER], "swu": W.URLS[W.SWU], "earlier": W.EARLIER}[k]: v for k, v in over.items()})
    return out


class Answer:
    headers = {}

    def __init__(self, url, content):
        self.url, self.content, self.status_code = url, content or b"", 404 if content is None else 200


def run_it(folder, served):
    """The whole connector over a stand-in for EIA's site: (exit code, header lines, rows, the requests)."""
    kept = {k: getattr(W.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
    seen = []

    def get(url, headers=None, timeout=None):
        seen.append((url, headers))
        return Answer(url, served[url])

    path = os.path.join(folder, "out", W.NAME + ".csv")
    before = os.path.getmtime(path) if os.path.exists(path) else None
    try:
        W.ip.RAW_DIR = os.path.join(folder, "raw")
        with mock.patch.dict(os.environ, {"ERW_LOCK_EXEMPT": "1"}), mock.patch.object(W.ip.requests, "get", get), mock.patch.object(W.ip.time, "sleep"):
            code = W.main(["--fresh", "--out-dir", os.path.join(folder, "out")])
    finally:
        for k, v in kept.items():
            setattr(W.ip, k, v)
    if not os.path.exists(path) or (code and os.path.getmtime(path) == before):
        return code, None, None, seen
    with open(path, encoding="utf-8") as h:
        lines = h.read().splitlines()
    return code, [x for x in lines if x.startswith("#")], list(csv.DictReader(x for x in lines if not x.startswith("#"))), seen


def series(rows, variable):
    return {r["ts_utc"][:4]: float(r["value"]) for r in rows if r["variable"] == variable}


class TheTables(unittest.TestCase):
    def test_production_in_pounds_and_a_withheld_year_is_no_zero(self):
        got = W.production(table3())
        self.assertEqual((got["2024"], got["2025"], got["2020"]), (657000.0, 2108521.0, None))
        self.assertEqual(W.review(table82())["1980"], 43700000.0)

    def test_the_two_production_tables_must_agree(self):
        self.assertEqual(W.agree(W.production(table3()), W.review(table82())), [str(y) for y in range(2020, 2026)])
        for last in ("2.13", "Withheld"):
            with self.subTest(last), self.assertRaises(RuntimeError):
                W.agree(W.production(table3()), W.review(table82(last)))

    def test_enrichment_by_country(self):
        got = W.enrichment(table16(range(2021, 2026)))
        self.assertEqual(got[("enrichment_from_russia", "Russia")]["2024"], 3042634.19)
        self.assertEqual(set(got[("enrichment_from_china", "China")].values()), {None})
        self.assertEqual({v for v, _ in got}, {"enrichment_from_china", "enrichment_from_russia", "enrichment_from_united_kingdom", "enrichment_from_united_states",
                                               "enrichment_from_europe_country_not_reported", "enrichment_from_country_not_reported",
                                               "enrichment_foreign_total", "enrichment_total"})
        # a country EIA begins to name is read; the note's letter and an earlier edition's number are one name
        new = W.enrichment(table16([2025], notes=("1", "2"), extra=[["South Korea", 100]]))
        self.assertEqual(new[("enrichment_from_south_korea", "South Korea")]["2025"], 100000.0)
        self.assertIn(("enrichment_from_europe_country_not_reported", "Europe"), new)

    def test_what_is_not_as_read_stops(self):
        bad = {"a unit": lambda: W.production(table3(unit="(million pounds U3O8)")), "a unit of 8.2": lambda: W.review(table82(unit="Short Tons")),
               "a mark": lambda: W.production(table3({**MADE, 2024: "NA"})), "a sum": lambda: W.enrichment(table16([2025], total_off=50)),
               "too much": lambda: W.enrichment(table16([2025], extra=[["France", 9000]])), "a row twice": lambda: W.enrichment(table16([2025], extra=[["Russia", 1]])),
               "no Russia": lambda: W.enrichment(table16([2025]).drop(index=4)), "a title": lambda: W.enrichment(table16([2025]).drop(index=0))}
        for what, f in bad.items():
            with self.subTest(what), self.assertRaises(RuntimeError):
                f()


class TheRun(unittest.TestCase):
    def test_a_table_is_written(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, rows, seen = run_it(d, files())
            self.assertEqual(V.main([os.path.join(d, "out", W.NAME + ".csv")]), 0)
        self.assertEqual((code, len(seen)), (0, 4))
        self.assertTrue(all(h == W.UA for _, h in seen))
        self.assertFalse([u for u, _ in seen if "archive" in u])
        made = series(rows, "us_production")
        self.assertEqual((made["1949"], made["2019"], made["2025"]), (360000.0, 170000.0, 2108521.0))
        self.assertNotIn("2020", made)
        self.assertEqual({r["source"] for r in rows if r["variable"] == "us_production" and r["ts_utc"] > "2020"}, {W.PROD})
        russia = series(rows, "enrichment_from_russia")
        self.assertEqual((sorted(russia), russia["2020"]), ([str(y) for y in range(2020, 2026)], 3220000.0))
        self.assertEqual({r["source_url"] for r in rows if r["variable"].startswith("enrichment_") and r["ts_utc"][:4] == "2020"}, {W.EARLIER})
        self.assertFalse([r for r in rows if "china" in r["variable"]])
        self.assertIn("Total uranium concentrate production 2020; China 2020, 2021, 2022, 2023, 2024, 2025", "\n".join(head))

    def test_the_newer_edition_stands(self):
        with tempfile.TemporaryDirectory() as d:
            _, _, rows, _ = run_it(d, files(earlier=book(table16(range(2020, 2025), russia={**RUSSIA, 2024: 9999}))))
        self.assertEqual(series(rows, "enrichment_from_russia")["2024"], 3042634.19)

    def test_a_year_no_edition_lists_any_more_is_kept(self):
        with tempfile.TemporaryDirectory() as d:
            run_it(d, files())
            again = files(swu=book(table16(range(2022, 2027), russia={**RUSSIA, 2026: 10})))
            # another machine: the earlier edition is not saved there, and EIA has taken it down
            os.rename(os.path.join(d, "raw"), os.path.join(d, "raw2"))
            again[W.EARLIER] = None
            code, _, rows, _ = run_it(d, again)
        self.assertEqual(code, 0)
        russia = series(rows, "enrichment_from_russia")
        self.assertEqual(sorted(russia), [str(y) for y in range(2020, 2027)])
        self.assertEqual({r["source_url"] for r in rows if r["variable"] == "enrichment_from_russia" and r["ts_utc"][:4] == "2020"}, {W.EARLIER})

    def test_a_disagreement_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, _, _ = run_it(d, files(mer=table82("3.5").to_csv(index=False).encode()))
        self.assertEqual((code, head), (1, None))

    def test_a_pause_is_asked_first(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(W.ip, "paused_host", lambda host: {"scope": "eia"}):
            code, head, _, seen = run_it(d, files())
        self.assertEqual((code, head, seen), (1, None, []))


class Offered(unittest.TestCase):
    KEYS = [(W.NAME, W.ENTITY, "us_production"), (W.NAME, W.ENTITY, "enrichment_from_russia")]

    def test_titles_in_plain_words(self):
        for key in self.KEYS:
            t = SR.title_of(*key)
            self.assertEqual(t, SR.TITLE_WORDS[key])
            self.assertTrue(t.endswith("in the year (EIA)"), t)
            self.assertNotIn("_", t)
        # and the whole Russia's part is a part of, given beside it and drawn by no niche (chain 975, both readers of uranium try 4)
        self.assertEqual(set(SR.DERIVED_OK[W.NAME]), {k[2] for k in self.KEYS} | {"enrichment_total"})

    def catalog(self, folder):
        over = os.path.join(folder, "out")
        with mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": over}):
            cat = [e for e in SR.warehouse_catalog(over) if e["table"] == W.NAME]
            return cat, [SR.pull(e, None, table_dir=over) for e in cat]

    def test_the_two_and_no_other_are_offered_once_long_enough(self):
        with tempfile.TemporaryDirectory() as d:
            run_it(d, files())
            cat, got = self.catalog(d)
            # Russia's six years are fewer than a drawn series needs, and are let through by name (series.SHORT_YEARLY)
            made = got[[e["variable"] for e in cat].index("us_production")]
            self.assertEqual((made["unit"], made["points"][-1]), ("lb", ["2025-01-01", 2108521.0]))
            self.assertNotIn("2020-01-01", [p[0] for p in made["points"]])
            with mock.patch.object(SR, "SHORT_YEARLY", {}):
                self.assertEqual([e["variable"] for e in self.catalog(d)[0]], ["us_production"])
        self.assertEqual({(e["table"], e["entity"], e["variable"]) for e in cat}, set(self.KEYS))
        self.assertEqual({(e["unit"], e["freq"]) for e in cat}, {("lb", "P1Y"), ("SWU", "P1Y")})


class TheFiles(unittest.TestCase):
    def test_no_em_dash(self):
        for f in ("warehouse/connectors/eia_uranium_supply.py", "docs/methods/eia_uranium_supply.md", "tests/test_session31013_uranium_supply.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                t = h.read()
            self.assertFalse(chr(0x2014) in t or chr(0x2013) in t, f)


if __name__ == "__main__":
    unittest.main()
