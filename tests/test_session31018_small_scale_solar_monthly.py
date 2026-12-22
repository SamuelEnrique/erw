"""Session 31018: eia_small_scale_solar_monthly. No network: a workbook in the form EIA's table 6.1.B has, its figures made
up for the test, and a stand-in for the request of the whole run.

    python -m unittest tests.test_session31018_small_scale_solar_monthly -v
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
import eia_small_scale_solar_monthly as W  # noqa: E402
import erw_validate as V  # noqa: E402

SHORT = {"September": "Sept"}      # as EIA writes it


def row(name, res):
    return [name, res, 500.5, 100, round(res + 600.5, 1)]


def book(first=2025, last=(2026, 3), title=W.TITLE + ":", heads=("Residential", "Commercial", "Industrial", "Total"), change=None, base=1000):
    """The months from January of `first`: the residential capacity goes up by 10 MW a month and by 50 more each January."""
    year, n = last
    out = [[title] + [None] * 4, [f"2016 - {W.MONTHS[n - 1]} {year}"] + [None] * 4, ["Period", *heads], ["Annual Totals"] + [None] * 4]
    body, annual, mw = [], [], base
    for y in range(first, year + 1):
        body.append([f"Year {y}"] + [None] * 4)
        for i, m in enumerate(W.MONTHS[:n if y == year else 12]):
            mw += 60 if i == 0 else 10
            body.append(row(SHORT.get(m, m), mw))
        if y < year:
            annual.append(row(y, mw))
    f = pd.DataFrame(out + annual + body + [[f"Values for {year - 1} are final. Values for {year} are preliminary.\nEstimated."] + [None] * 4])
    if change:
        change(f)
    b = io.BytesIO()
    f.to_excel(b, header=False, index=False)
    return b.getvalue()


class Answer:
    status_code = 200
    headers = {"Last-Modified": "Tue, 24 Nov 2026 17:34:23 GMT"}

    def __init__(self, url, content):
        self.url, self.content = url, content


def run_it(folder, content):
    """The whole connector over a stand-in for EIA's site: (exit code, header, rows, the addresses asked)."""
    kept = {k: getattr(W.ip, k) for k in ("OUT_DIR", "LOG_DIR", "RAW_DIR", "METADATA_DIR", "STATUS_DIR")}
    seen = []

    def get(url, headers=None, timeout=None):
        seen.append(url)
        assert headers == W.UA
        return Answer(url, content)

    try:
        with mock.patch.dict(os.environ, {"ERW_LOCK_EXEMPT": "1"}), mock.patch.object(W.ip.requests, "get", get), mock.patch.object(W.ip.time, "sleep"):
            code = W.main(["--out-dir", folder])
    finally:
        for k, v in kept.items():
            setattr(W.ip, k, v)
    path = os.path.join(folder, W.NAME + ".csv")
    if not os.path.exists(path):
        return code, None, None, seen
    with open(path, encoding="utf-8") as h:
        lines = h.read().splitlines()
    return code, "\n".join(x for x in lines if x.startswith("#")), list(csv.DictReader(x for x in lines if not x.startswith("#"))), seen


def series(rows, variable):
    return {r["ts_utc"][:7]: float(r["value"]) for r in rows if r["variable"] == variable}


class TheRun(unittest.TestCase):
    def test_the_table(self):
        with tempfile.TemporaryDirectory() as d:
            code, head, rows, seen = run_it(d, book())
            self.assertEqual(V.main([os.path.join(d, W.NAME + ".csv")]), 0)
        self.assertEqual((code, seen), (0, [W.URL]))
        self.assertNotIn("archive", W.URL)
        res = series(rows, "residential_capacity")
        self.assertEqual((len(res), res["2025-01"], res["2025-12"], res["2026-03"]), (15, 1060, 1170, 1250))
        self.assertEqual((series(rows, "total_capacity")["2025-09"], series(rows, "industrial_capacity")["2025-09"]), (1740.5, 100))
        self.assertEqual({(r["unit"], r["freq"], r["geo"], r["entity"]) for r in rows}, {("MW", "P1M", "US", W.ENTITY)})
        self.assertIn("Values for 2025 are final. Values for 2026 are preliminary.", head)

    def test_no_january_has_an_added_value(self):
        with tempfile.TemporaryDirectory() as d:
            _, head, rows, _ = run_it(d, book())
        got = series(rows, "residential_capacity_added")
        self.assertEqual((set(got.values()), len(got)), ({10}, 13))
        self.assertFalse([m for m in got if m.endswith("-01")])
        self.assertIn("2026-01 60.0 MW", head)      # the step is said, not hidden

    def test_a_month_no_longer_listed_is_kept(self):
        with tempfile.TemporaryDirectory() as d:
            run_it(d, book())
            code, _, rows, _ = run_it(d, book(2026, (2027, 2), base=5000))
        res = series(rows, "residential_capacity")
        self.assertEqual((code, len(res), res["2025-12"], res["2026-01"]), (0, 12 + 14, 1170, 5060))


class Stops(unittest.TestCase):
    def test_what_is_not_as_read_writes_nothing(self):
        def put(r, c, v):
            return lambda f: f.isetitem(c, [v if i == r else x for i, x in enumerate(f[c])])
        bad = {"a title": book(title=W.TITLE.replace("Megawatts", "Kilowatts")), "a heading": book(heads=("Residential", "Industrial", "Commercial", "Total")),
               "a sum": book(change=put(6, 4, 1.0)), "a mark": book(change=put(6, 1, "NM")), "the annual figure": book(change=lambda f: (put(4, 1, 1171)(f), put(4, 4, 1771.5)(f))),
               "a month left out": book(change=lambda f: f.drop(index=8, inplace=True)), "the span": book(change=put(1, 0, "2016 - April 2026"))}
        for what, content in bad.items():
            with self.subTest(what), tempfile.TemporaryDirectory() as d:
                self.assertEqual(run_it(d, content)[:2], (1, None))

    def test_a_pause_is_asked_first(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(W.ip, "paused_host", lambda host: {"scope": "eia"}):
            self.assertEqual(run_it(d, book()), (1, None, None, []))


class TheFiles(unittest.TestCase):
    def test_no_long_dash(self):
        for f in ("warehouse/connectors/eia_small_scale_solar_monthly.py", "docs/methods/eia_small_scale_solar_monthly.md", "tests/test_session31018_small_scale_solar_monthly.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                t = h.read()
            self.assertFalse(chr(0x2014) in t or chr(0x2013) in t, f)


if __name__ == "__main__":
    unittest.main()
