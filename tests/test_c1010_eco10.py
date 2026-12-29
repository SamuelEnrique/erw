"""Chain 1010, Part 2, item ECO-10: the day of Uri's largest shortfall of net generation fell on a Sunday.

Energy Research Warehouse (ERW). /events/uri-2021 said the largest shortfall against the 2019 and 2020 average for the
same day was -186,530.50 MWh on 2021-02-21, "after the storm". 21 February 2021 was a Sunday; the same calendar day
was a Thursday in 2019 and a Friday in 2020, so most of that gap is the weekday. Now the page says, in the open under
the chart: "It fell on a Sunday, set against a Thursday and a Friday. Against the Sundays of those years the gap is
37,630.50 MWh." The words "after the storm" are gone from that sentence, and the -186,530.50 stays.

Nothing is typed: the weekdays are the dates' own, and the gap is the day's net generation less the mean of the days
364 and 728 days before it (24 February 2019 and 23 February 2020), three rows of the table the page already reads.
The test works the figure out again from the public rows the replication keeps.

    python -m unittest tests.test_c1010_eco10 -v
"""

import csv
import datetime as dt
import html as htmllib
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
PAGE = ("site", "app", "events", "uri-2021", "page.tsx")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def net_generation():
    """Uri's net generation by day, from the public rows of the replication (the rows the page is drawn on here)."""
    out = {}
    with open(os.path.join(ROOT, "replication", "events", "window_rows.csv"), encoding="utf-8", newline="") as f:
        rows = csv.DictReader(x for x in f if not x.startswith("#"))
        for r in rows:
            if r.get("event") == "uri_2021" and r["variable"] == "net_generation_mwh":
                out[r["ts_utc"][:10]] = float(r["value"])
    return out


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "uri.json")
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-events-draw.mjs", out, "uri-2021"],
                                   cwd=SITE, capture_output=True, text=True, timeout=1200, encoding="utf-8")
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError((r.stdout + r.stderr)[-1500:])
            with open(out, encoding="utf-8") as f:
                page = json.load(f)["uri-2021"]
        if "error" in page:
            raise AssertionError(page["error"])
        cls.html = page["html"]
        cls.words = text(page["html"])

    def gap(self):
        v = net_generation()
        day = dt.date(2021, 2, 21)
        before = [(day - dt.timedelta(days=n)).isoformat() for n in (364, 728)]
        self.assertEqual(before, ["2020-02-23", "2019-02-24"])
        self.assertEqual([dt.date.fromisoformat(d).strftime("%A") for d in [day.isoformat(), "2019-02-21", "2020-02-21"] + before],
                         ["Sunday", "Thursday", "Friday", "Sunday", "Sunday"])
        return v[day.isoformat()] - (v[before[0]] + v[before[1]]) / 2, v[day.isoformat()] - (v["2019-02-21"] + v["2020-02-21"]) / 2

    def test_the_sentence_is_drawn_with_the_gap_worked_out_from_the_rows(self):
        sundays, same_days = self.gap()
        self.assertAlmostEqual(same_days, -186530.5, places=2)
        self.assertAlmostEqual(sundays, -37630.5, places=2)
        self.assertIn(f"It fell on a Sunday, set against a Thursday and a Friday. Against the Sundays of those years the gap is {abs(sundays):,.2f} MWh.", self.words)
        self.assertIn("the gap is 37,630.50 MWh.", self.words)

    def test_it_stands_in_the_open_under_the_net_generation_chart(self):
        at = self.html.index("data-uri-weekday=")
        tag = self.html[self.html.rindex("<", 0, at):self.html.index(">", at) + 1]
        self.assertIn('data-uri-weekday="2020-02-23,2019-02-24"', tag)
        self.assertNotIn("title=", tag)
        # no fold is open around it: every <details> before it is closed again
        before = self.html[:at]
        self.assertEqual(before.count("<details"), before.count("</details>"))
        section = before[before.rindex("<h2"):]
        self.assertIn("Net generation", text(section))
        self.assertIn("Largest shortfall against the 2019 and 2020 average for the same day", text(section))

    def test_after_the_storm_is_gone_from_that_sentence_and_the_figure_stays(self):
        self.assertRegex(self.words, r"Largest shortfall against the 2019 and 2020 average for the same day: -186,530\.50 MWh on 2021-02-21; during the outages "
                                     r"net generation stayed above that average\. It fell on a Sunday")
        self.assertNotIn("2021-02-21, after the storm", self.words)
        # the lowest hour of demand, on 24 February, keeps its words: the item names the shortfall's line alone
        self.assertIn("on 2021-02-24, after the storm.", self.words)

    def test_the_pages_decisions_say_the_one_value_it_computes(self):
        self.assertIn("The page computes no value of its own outside the estimates, but for one on the Winter Storm Uri page: the day of the largest shortfall "
                      "of net generation against its own weekday, that day less the mean of the days 364 and 728 days before it.", self.words)

    def test_the_spans_of_the_page_are_kept(self):
        self.assertIn('data-uri-order="1"', self.html)
        self.assertIn('data-uri-ceiling="1"', self.html)


class TheSource(unittest.TestCase):
    def test_nothing_is_typed(self):
        s = src(*PAGE)
        self.assertNotIn(EM, s)
        for typed in ("37,630", "37630", "Sunday", "Thursday", "Friday", "2019-02-24", "2020-02-23"):
            self.assertNotIn(typed, re.sub(r"^\s*//.*$", "", s, flags=re.M), typed)
        self.assertIn("data-uri-weekday", s)

    def test_the_method_note_says_it(self):
        note = " ".join(src("docs", "methods", "events.md").split())
        self.assertIn("It fell on a Sunday, set against a Thursday and a Friday. Against the Sundays of those years the gap is 37,630.50 MWh.", note)
        self.assertIn("(chain 1010, 29 December 2026)", note)
        self.assertNotIn(EM, note)


if __name__ == "__main__":
    unittest.main()
