"""Chain 1010, item ECO-09: the index of events sets the regions an event reached beside an ordinary two weeks.

Energy Research Warehouse (ERW). Each card of /events read "Reached N of M regions", a region being counted when its
demand over the window stood 5 percent or more from its baseline. That is no rare thing: over ordinary stretches of
two weeks the same count is 5 of the 13 regions by the middle stretch. The card now reads "Demand stood 5 percent or
more from the two years before in N of 13 regions. An ordinary two weeks: M.", with M worked out by the page from the
regions' own files of daily demand (site/data/regions/demand/), and this test works M out again on its own.

    python -m unittest tests.test_c1010_eco09 -v
"""

import datetime as dt
import html as htmllib
import json
import os
import re
import statistics
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
CODES = ["cal", "car", "cent", "fla", "mida", "midw", "ne", "nw", "ny", "se", "sw", "ten", "tex"]
EVENTS = ("uri_2021", "covid_2020", "caiso_heat_2020", "caiso_heat_2022", "elliott_2022", "ercot_heat_2023", "cold_2025", "east_heat_2025", "cold_2026")
DAYS, OFFSETS, PCT, ENOUGH = 14, (364, 728), 5, 0.9
day = dt.date.fromisoformat


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def windows():
    """The nine event windows as the site's code holds them: {event: (first day, last day)}."""
    body = src("site", "lib", "eventstudy.ts").split("export const WINDOWS")[1].split("};")[0]
    return {k: (day(a), day(b)) for k, a, b in re.findall(r'(\w+): \["(\d{4}-\d\d-\d\d)", "(\d{4}-\d\d-\d\d)"\]', body)}


def ordinary():
    """The count of regions reached in every ordinary stretch of two weeks, worked out here from the region files:
    [count for each stretch], with the first and last start."""
    series = {}
    for c in CODES:
        with open(os.path.join(SITE, "data", "regions", "demand", f"{c}.json"), encoding="utf-8") as f:
            d = json.load(f)["daily"]
        series[c] = {day(x): v for x, v in zip(d["days"], d["demand_mwh"]) if v is not None}
    events = set()
    for a, b in windows().values():
        x = a
        while x <= b:
            events.add(x)
            x += dt.timedelta(days=1)
    start = min(min(s) for s in series.values()) + dt.timedelta(days=max(OFFSETS))
    last = max(max(s) for s in series.values())
    got = []
    while start + dt.timedelta(days=DAYS - 1) <= last:
        own = [start + dt.timedelta(days=i) for i in range(DAYS)]
        if not any((x - dt.timedelta(days=o)) in events for x in own for o in (0,) + OFFSETS):
            hit = 0
            for s in series.values():
                ok = [x for x in own if x in s and all((x - dt.timedelta(days=o)) in s for o in OFFSETS)]
                if len(ok) < ENOUGH * DAYS:
                    continue
                a = sum(s[x] for x in ok)
                b = sum(s[x - dt.timedelta(days=o)] for x in ok for o in OFFSETS) / len(OFFSETS)
                hit += abs(100 * (a - b) / b) >= PCT
            got.append((start, hit))
        start += dt.timedelta(days=1)
    return got


class TheRegionFiles(unittest.TestCase):
    def test_an_ordinary_two_weeks_is_5_of_13_regions(self):
        got = [h for _, h in ordinary()]
        self.assertGreater(len(got), 1000)
        self.assertEqual(statistics.median(got), 5)
        self.assertEqual(round(statistics.mean(got)), 5)

    def test_every_event_file_sets_its_window_against_two_years(self):
        for ev in EVENTS:
            with open(os.path.join(SITE, "data", "regions", "events", f"{ev}.json"), encoding="utf-8") as f:
                self.assertEqual(len(json.load(f)["baseline_offsets_days"]), 2, ev)


class TheIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "pages.json")
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-events-draw.mjs", out, "index"],
                                   cwd=SITE, capture_output=True, text=True, timeout=1200, encoding="utf-8")
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError((r.stdout + r.stderr)[-1500:])
            with open(out, encoding="utf-8") as f:
                page = json.load(f)["index"]
        if "error" in page:
            raise AssertionError(page["error"][:1500])
        cls.html = page["html"]
        cls.lines = {ev: m for ev in EVENTS for m in [re.search(r'<span data-regions-reached="' + ev + r'"[\s\S]*?<span data-regions-reached-end="1">', cls.html)] if m}
        cls.got = ordinary()

    def fig(self, line, key):
        m = re.search(r'<span data-n="' + re.escape(key) + r'">([^<]*)</span>', line)
        return m.group(1) if m else None

    def test_every_card_says_the_sentence_with_its_own_count_and_m(self):
        self.assertEqual(sorted(self.lines), sorted(EVENTS))
        m_page = set()
        for ev, m in self.lines.items():
            line = m.group(0)
            n = self.fig(line, f"reached|{ev}|n")
            self.assertIsNotNone(n, ev)
            got = re.search(r"An ordinary two weeks: (\d+(?:\.\d)?)\.", text(line))
            self.assertIsNotNone(got, ev)
            m_page.add(got.group(1))
            self.assertIn(f"Demand stood 5 percent or more from the two years before in {n} of 13 regions. An ordinary two weeks: {got.group(1)}.", text(line), ev)
            self.assertNotIn("Reached", text(line), ev)
        self.assertEqual(m_page, {"5"}, "M is 5")

    def test_m_is_the_region_files_own(self):
        counts = [h for _, h in self.got]
        line = self.lines["elliott_2022"].group(0)
        span = re.search(r'<span data-ordinary-two-weeks="([^"]+)" title="([^"]+)"', line)
        self.assertIsNotNone(span)
        self.assertEqual(float(span.group(1)), statistics.median(counts))
        why = htmllib.unescape(span.group(2))
        self.assertIn(f"Of {len(counts):,} ordinary stretches of 14 days", why)
        self.assertIn(f"the mean is {statistics.mean(counts):.1f}", why)
        first, last = self.got[0][0], self.got[-1][0]
        self.assertIn(f"{first.day} {first.strftime('%B %Y')}", why)
        self.assertIn(f"{last.day} {last.strftime('%B %Y')}", why)
        # how often an ordinary stretch has as many regions as this event
        n = int(self.fig(line, "reached|elliott_2022|n"))
        share = 100 * sum(1 for c in counts if c >= n) / len(counts)
        self.assertIn(f"{n} or more regions: {share:.1f} percent of them", why)

    def test_what_the_card_had_is_kept(self):
        for ev, m in self.lines.items():
            line = m.group(0)
            of = self.fig(line, f"reached|{ev}|of")
            self.assertIsNotNone(of, ev)
            self.assertIn(f"Of {of} measured:", text(line), ev)
            self.assertIn("Default: 5 percent, this page's own choice", htmllib.unescape(line), ev)
            self.assertIn("Source: EIA Form EIA-930, by region.", line, ev)
            self.assertIn(f'href="/events/{ev.replace("_", "-")}#whole-country"', line, ev)
        self.assertIn("Carolinas, Central, Florida, Mid-Atlantic, Midwest, New York, Southeast, Southwest, Tennessee, Texas", text(self.lines["elliott_2022"].group(0)))

    def test_the_line_stands_in_no_fold(self):
        for ev, m in self.lines.items():
            before = self.html[:m.start()]
            self.assertEqual(before.count("<details"), before.count("</details>"), ev)


class TheSource(unittest.TestCase):
    def test_m_is_not_typed_and_the_note_says_how_it_is_made(self):
        lib = src("site", "lib", "ordinaryweeks.ts")
        self.assertIn('readRegionFile<', lib)
        self.assertNotRegex(lib, r"median: 5\b|\b4\.\d\b")
        c = src("site", "app", "events", "WholeCountry.tsx")
        self.assertIn("An ordinary two weeks: ", c)
        self.assertNotIn("An ordinary two weeks: 5", c)
        note = " ".join(src("docs", "methods", "events.md").split())
        self.assertIn('"Demand stood 5 percent or more from the two years before in N of 13 regions. An ordinary two weeks: M." on `/events`', note)
        for p in (("site", "lib", "ordinaryweeks.ts"), ("site", "app", "events", "WholeCountry.tsx"), ("docs", "methods", "events.md")):
            self.assertNotIn(EM, src(*p), p)


if __name__ == "__main__":
    unittest.main()
