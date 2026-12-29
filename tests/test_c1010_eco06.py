"""Chain 1010, item ECO-06: why an event page gives no weather share is said in the open, and the 2023 estimate's
stations are named as the rows hold them.

Energy Research Warehouse (ERW). Where an event day was colder or hotter than every baseline day the page gives no
share of its estimate to weather. The sentence that says so with its counts ("9 of the window's 18 days were colder
than any baseline day ...") stood in a hover; it now stands in a line of its own under the temperature-controlled
estimate. The decisions list said ERCOT's temperatures are Dallas-Fort Worth's and Houston's; for the 2023 heat (and
for COVID-19) the rows hold Dallas-Fort Worth alone, and the list now says so.

Drawn from the public rows the replication keeps (replication/events/window_rows.csv); no table, no request.

    python -m unittest tests.test_c1010_eco06 -v
"""

import csv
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
PAGES = ("index", "uri-2021", "covid-2020", "caiso-heat-2020", "caiso-heat-2022", "elliott-2022", "ercot-heat-2023")
# event days outside every baseline day, as docs/methods/event_study.md tables them: (days in the fit, colder, hotter)
OUTSIDE = {"uri-2021": (18, 9, 0), "caiso-heat-2020": (14, 1, 8), "elliott-2022": (11, 6, 0), "ercot-heat-2023": (41, 0, 22)}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def stations():
    """{event: the stations its rows hold degree days for} from the replication's public rows."""
    out = {}
    with open(os.path.join(ROOT, "replication", "events", "window_rows.csv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"].startswith("noaa:") and r["variable"] == "hdd_65f":
                out.setdefault(r["event"], set()).add(r["entity"][5:])
    return out


class ThePages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "pages.json")
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-events-draw.mjs", out] + list(PAGES),
                                   cwd=SITE, capture_output=True, text=True, timeout=1200, encoding="utf-8", env=dict(os.environ, EVENTS_DRAW_UNHELD="1"))
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError((r.stdout + r.stderr)[-1500:])
            with open(out, encoding="utf-8") as f:
                cls.pages = json.load(f)
        for k, v in cls.pages.items():
            if "error" in v:
                raise AssertionError(f"{k}: {v['error'][:1200]}")

    def default(self, slug, key="temperature"):
        m = re.search(r'<span[^>]*data-decision-default="' + key + r'"[^>]*>([\s\S]*?)</span>', self.pages[slug]["html"])
        return text(m.group(1)) if m else None

    def test_the_sentence_on_the_days_outside_the_baseline_stands_under_the_estimate(self):
        for slug, (days, colder, hotter) in OUTSIDE.items():
            h = self.pages[slug]["html"]
            m = re.search(r'<p[^>]*data-weather-outside-why="' + f"{colder},{hotter}" + r'"[^>]*>([\s\S]*?)</p>', h)
            self.assertIsNotNone(m, slug)
            said = text(m.group(1))
            was = lambda n: f"{n} of the window's {days} days {'was' if n == 1 else 'were'}"  # noqa: E731
            if colder:
                self.assertIn(f"{was(colder)} colder than any baseline day (heating degree days to ", said, slug)
            if hotter:
                self.assertIn(f"{was(hotter)} hotter than any baseline day (cooling degree days to ", said, slug)
            self.assertIn("No baseline day says what the grid's demand is at such a temperature, so no share is given.", said, slug)
            # under the estimate: the paragraph before it is the temperature-controlled estimate's
            before = h[:m.start()]
            last = before[before.rindex("<p "):]
            self.assertIn("Controlling for temperature", text(last), slug)
            self.assertIn("No share of the estimate is put down to weather.", text(last), slug)
            # in the open: in no fold and in no hover
            self.assertEqual(before.count("<details"), before.count("</details>"), slug)
            self.assertNotIn('role="tooltip"', m.group(0), slug)

    def test_no_hover_holds_it_any_more(self):
        for slug, v in self.pages.items():
            self.assertNotIn("weather-outside-", v["html"].replace("data-weather-outside-why", ""), slug)
            self.assertNotIn("why no share is given", v["html"], slug)
            for tip in re.findall(r'<span role="tooltip"[^>]*>([\s\S]*?)</span></span>', v["html"]):
                self.assertNotIn("than any baseline day", tip, slug)

    def test_a_window_inside_its_baseline_says_nothing_of_it_and_keeps_its_share(self):
        h = self.pages["caiso-heat-2022"]["html"]
        self.assertNotIn("data-weather-outside-why", h)
        self.assertIn("The weather terms account for", text(h))

    def test_the_2023_estimate_is_said_to_rest_on_dfw_alone(self):
        held = stations()
        self.assertEqual(held["ercot_heat_2023"], {"DFW"}, "the rows no longer hold Dallas-Fort Worth alone for the 2023 heat: the decisions' line is to follow")
        d = self.default("ercot-heat-2023")
        self.assertIn("DFW alone", d)
        self.assertNotIn("DFW and IAH", d)
        self.assertIn("IAH", d)   # and says which station is not held

    def test_covid_names_the_stations_its_rows_hold(self):
        held = stations()["covid_2020"]
        self.assertEqual(held, {"BOS", "DFW", "JFK", "LAX", "MSP", "OKC", "PHL", "SAC"})
        d = self.default("covid-2020")
        self.assertIn("ERCOT DFW alone", d)
        self.assertIn("PJM PHL alone", d)
        self.assertNotIn("DFW and IAH", d)
        self.assertNotIn("PHL and ORD", d)

    def test_the_other_pages_and_the_index_name_both_and_the_exception(self):
        held = stations()
        self.assertEqual(held["uri_2021"], {"DFW", "IAH"})
        self.assertLessEqual({"DFW", "IAH", "PHL", "ORD"}, held["elliott_2022"])
        for slug in ("index", "uri-2021", "elliott-2022", "caiso-heat-2020"):
            d = self.default(slug)
            self.assertIn("ERCOT DFW and IAH", d, slug)
            self.assertIn("DFW alone", d, slug)
            self.assertIn("2023", d, slug)


class TheSource(unittest.TestCase):
    def test_the_note_and_the_code_say_it(self):
        c = src("site", "components", "EventStudy.tsx")
        self.assertNotIn("<Tip id={`weather-outside-", c)
        self.assertIn("data-weather-outside-why=", c)
        note = " ".join(src("docs", "methods", "event_study.md").split())
        self.assertIn("ERCOT's 2023 heat and COVID-19 rest on DFW alone", note)
        self.assertIn("in a line of its own under the temperature-controlled estimate (chain 1010", note)
        for p in (("site", "components", "EventStudy.tsx"), ("site", "app", "events", "Decisions.tsx"), ("docs", "methods", "event_study.md"), ("docs", "methods", "events.md")):
            self.assertNotIn(EM, src(*p), p)


if __name__ == "__main__":
    unittest.main()
