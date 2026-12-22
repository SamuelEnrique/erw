"""Session 31015: eia_net_metering_monthly. No network: a small workbook in the form EIA's has, its figures made up for the
test, and a stand-in for the requests of the whole run.

    python -m unittest tests.test_session31015_net_metering_monthly -v
"""

import csv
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
import eia_net_metering_monthly as W  # noqa: E402
import erw_validate as V  # noqa: E402

SMALL, BIG, WEST = (1, "Small Power", "VT"), (2, "Big Electric", "VT"), (3, "West Light", "CA")
SUN, EVER = (91, "Sun Owner", "CA"), (92, "Ever Owner", "VT")
UTILITIES = {1: {SMALL: 100, BIG: 6000, WEST: 50000}, 2: {SMALL: 110, BIG: 6010, WEST: 50500}, 3: {SMALL: 120, BIG: 16000, WEST: 51100}}
OWNERS = {1: {SUN: 9000, EVER: 100}, 2: {SUN: 9100, EVER: 100}, 3: {SUN: 9250, EVER: 5000}}


def frame(title, rows, utility=True, customers="Customers"):
    """A sheet: three rows of headings, the data, EIA's note. rows: (month, state, number, name, status, MW, homes)."""
    ids = ["Year", "Month", "State"] + (["Utility Number", "Utility Name"] if utility else []) + ["Data Status"] + (["Type"] if utility else [])
    n = len(ids) - (1 if utility else 0)
    tech = [title, "Utility Characteristics"] + [None] * (n - 2) + ["Photovoltaic"] + [None] * (4 if utility else 3) + ["Wind", None]
    block = [None] * n + ["Capacity MW", None] + ([None] if utility else []) + [customers, None, "Customers", None]
    low = ids + ["Residential", "Total", "Residential", "Total", "Residential", "Total"]
    out = [tech, block, low]
    for year, month, state, number, name, status, mw, homes in rows:
        out.append([year, month, state] + ([number, name] if utility else []) + [status] + (["AC"] if utility else []) + [mw, mw, homes, homes, 7, 7])
    return pd.DataFrame(out + [["Note: made up."] + [None] * (len(low) - 1)])


def book(utilities=None, owners=None, year=2026, status="Preliminary", us_off=0, customers="Customers", drop=None, mark="."):
    utilities, owners = utilities or UTILITIES, owners or OWNERS
    level, state, us, own, own_us = [], [], [], [], []
    for m, by in utilities.items():
        level += [(year, m, s, n, name, status, h / 100, h) for (n, name, s), h in by.items()] + [(year, m, "VT", 99999, f"Adjustment {year}", status, 5, ".")]
        for s in ("VT", "CA"):
            h = sum(v for (_, _, x), v in by.items() if x == s)
            state.append((year, m, s, None, None, status, h / 100 + (5 if s == "VT" else 0), h))
        state.append((year, m, "AL", None, None, status, "NM", mark))
        us.append((year, m, "US", None, None, status, sum(by.values()) / 100 + 5, sum(by.values()) + us_off))
    for m, by in owners.items():
        own += [(year, m, s, n, name, status, h / 100, h) for (n, name, s), h in by.items()] + [(year, m, "PR", 91, "Sun Owner", status, 1, 700)]
        own_us.append((year, m, "US", 91, "Sun Owner", status, 1, sum(by.values()) + 700))
    sheets = {W.UTILITY_SHEET: frame("Utility Level Data - States", level), W.OWNER_SHEET: frame("Utility Level Data by State - TPOs", own),
              W.OWNER_US_SHEET: frame("Utility Level Data - TPOs", own_us), W.STATE_SHEET: frame("Aggregated State Level Data", state, False),
              W.US_SHEET: frame("US Aggregated Data", us, False, customers)}
    b = io.BytesIO()
    with pd.ExcelWriter(b) as w:
        for name, f in sheets.items():
            if name != drop:
                f.to_excel(w, sheet_name=name, header=False, index=False)
    return b.getvalue()


LINKS = ('<a href="./xls/net_metering2026.xlsx">2026</a><a href="./archive/xls/net_metering2025.xlsx">2025</a>'
         '<a href="./archive/xls/net_metering_2027.xlsx">x</a><a href="./xls/non_netmetering2027.xlsx">x</a>')


class Answer:
    status_code = 200
    headers = {"Last-Modified": "Tue, 24 Nov 2026 17:34:23 GMT"}

    def __init__(self, url, content):
        self.url, self.content = url, content


def run_it(folder, content, page=LINKS, saved=None):
    """The whole connector over a stand-in for EIA's site: (exit code, header, rows, the addresses asked)."""
    kept = {k: getattr(W.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
    seen = []

    def get(url, headers=None, timeout=None):
        seen.append(url)
        assert headers == W.UA
        return Answer(url, page.encode() if url == W.PAGE else content)

    path = os.path.join(folder, W.NAME + ".csv")
    before = os.path.exists(path)
    try:
        with mock.patch.dict(os.environ, {"ERW_LOCK_EXEMPT": "1"}), mock.patch.object(W.ip.requests, "get", get), mock.patch.object(W.ip.time, "sleep"):
            code = W.main(["--out-dir", folder] + (["--saved", saved] if saved else []))
    finally:
        for k, v in kept.items():
            setattr(W.ip, k, v)
    if not os.path.exists(path) or (code and not before):
        return code, None, None, seen
    with open(path, encoding="utf-8") as h:
        lines = h.read().splitlines()
    return code, "\n".join(x for x in lines if x.startswith("#")), list(csv.DictReader(x for x in lines if not x.startswith("#"))), seen


def series(rows, geo, variable):
    return {r["ts_utc"][:7]: float(r["value"]) for r in rows if r["geo"] == geo and r["variable"] == variable}


class TheRun(unittest.TestCase):
    def test_the_table(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, rows, seen = run_it(d, book())
            self.assertEqual(V.main([os.path.join(d, W.NAME + ".csv")]), 0)
        self.assertEqual((code, seen), (0, [W.PAGE, W.PAGE + "xls/net_metering2026.xlsx"]))
        self.assertEqual(series(rows, "US", "homes"), {"2026-01": 56100, "2026-02": 56620, "2026-03": 67220})
        self.assertEqual(series(rows, "US", "capacity")["2026-01"], 566)      # EIA's adjustment is in it
        self.assertEqual(series(rows, "US-VT", "homes_added"), {"2026-02": 20, "2026-03": 10000})
        self.assertEqual({(r["unit"], r["freq"], r["vintage"]) for r in rows if r["variable"] == "capacity"}, {("MW", "P1M", "2026-11-24T17:34:23Z")})
        # EIA's marks have no row, and no January has a change without its December
        self.assertFalse([r for r in rows if r["geo"] == "US-AL"])
        self.assertFalse([r for r in rows if "_added" in r["variable"] and r["ts_utc"][:7] == "2026-01"])
        self.assertIn("left out for the U.S.: 2026-01.", head)

    def test_a_step_of_one_report_is_named_and_left_out(self):
        with tempfile.TemporaryDirectory() as d:
            _, head, rows, _ = run_it(d, book())
        self.assertEqual(series(rows, "US", "homes_added"), {"2026-02": 520, "2026-03": 10600})
        self.assertEqual(series(rows, "US", "homes_added_steps_out"), {"2026-02": 520, "2026-03": 610})
        self.assertIn("utilities: 2026-03 Big Electric, 6,010 to 16,000; third party owners: 2026-03 Ever Owner, 100 to 5,000", head)
        self.assertEqual({r["geo"] for r in rows if r["variable"].endswith("_steps_out")}, {"US"})

    def test_third_party_owners_without_puerto_rico(self):
        with tempfile.TemporaryDirectory() as d:
            _, _, rows, _ = run_it(d, book())
        self.assertEqual(series(rows, "US", "third_party_homes"), {"2026-01": 9100, "2026-02": 9200, "2026-03": 14250})
        self.assertEqual(series(rows, "US", "third_party_homes_added_steps_out"), {"2026-02": 100, "2026-03": 150})
        self.assertFalse([r for r in rows if r["geo"] == "US-PR"])

    def test_a_missing_month_stays_missing(self):
        with tempfile.TemporaryDirectory() as d:
            _, _, rows, _ = run_it(d, book({m: UTILITIES[m] for m in (1, 3)}, {m: OWNERS[m] for m in (1, 3)}))
        self.assertEqual(sorted(series(rows, "US", "homes")), ["2026-01", "2026-03"])
        self.assertFalse([r for r in rows if "_added" in r["variable"]])

    def test_an_earlier_year_is_kept_and_the_year_read_is_written_anew(self):
        with tempfile.TemporaryDirectory() as d:
            run_it(d, book())
            code, _, rows, _ = run_it(d, book({1: UTILITIES[3]}, {1: OWNERS[3]}, 2027), LINKS.replace("./xls/net_metering2026", "./xls/net_metering2027"))
            self.assertEqual(code, 0)
            self.assertEqual(sorted(series(rows, "US", "homes")), ["2026-01", "2026-02", "2026-03", "2027-01"])
            _, _, rows, _ = run_it(d, book({1: UTILITIES[1]}, {1: OWNERS[1]}))
        self.assertEqual(sorted(series(rows, "US", "homes")), ["2026-01", "2027-01"])


class January(unittest.TestCase):
    def step(self, december, status="Preliminary"):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as hand:
            with open(os.path.join(hand, "net_metering2025.xlsx"), "wb") as f:
                f.write(book({12: december}, {12: OWNERS[1]}, 2025, status))
            code, _, rows, seen = run_it(d, book(), saved=hand)
        self.assertEqual((code, len(seen)), (0, 2))
        self.assertFalse([u for u in seen if "archive" in u])
        self.assertIn("2025-12", series(rows, "US", "homes"))
        return series(rows, "US", "homes_added").get("2026-01"), series(rows, "US-CA", "homes_added").get("2026-01")

    def test_a_january_has_a_change_only_on_the_same_sample(self):
        same = {SMALL: 90, BIG: 5990, WEST: 49900}
        self.assertEqual(self.step(same), (120, 100))
        self.assertEqual(self.step({**same, (4, "Gone Co-op", "VT"): 900}), (None, 100))      # California's utilities are the same
        self.assertEqual(self.step(same, "Final"), (None, None))


class Stops(unittest.TestCase):
    def test_what_is_not_as_read_writes_nothing(self):
        bad = {"a heading": book(customers="Installations"), "a sum": book(us_off=5), "a sheet": book(drop=W.OWNER_SHEET), "a mark": book(mark="W"),
               "another year": book(year=2025)}
        for what, content in bad.items():
            with self.subTest(what), tempfile.TemporaryDirectory() as d:
                self.assertEqual(run_it(d, content)[:2], (1, None))

    def test_the_archive_is_never_asked(self):
        self.assertEqual(W.open_file(LINKS), (2026, W.PAGE + "xls/net_metering2026.xlsx"))
        with self.assertRaises(RuntimeError):
            W.open_file('<a href="./archive/xls/net_metering2025.xlsx">2025</a>')

    def test_a_pause_is_asked_first(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(W.ip, "paused_host", lambda host: {"scope": "eia"}):
            self.assertEqual(run_it(d, book()), (1, None, None, []))


class TheFiles(unittest.TestCase):
    def test_no_long_dash(self):
        for f in ("warehouse/connectors/eia_net_metering_monthly.py", "docs/methods/eia_net_metering_monthly.md", "tests/test_session31015_net_metering_monthly.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                t = h.read()
            self.assertFalse(chr(0x2014) in t or chr(0x2013) in t, f)


if __name__ == "__main__":
    unittest.main()
