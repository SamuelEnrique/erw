"""Chain 1010, item ECO-03: an event page no longer says "The interval excludes zero" as its verdict.

Energy Research Warehouse (ERW). Each event page gives a pooled effect with a 95 percent interval from a regression
that treats each day as an independent draw, and read "The interval excludes zero." after it. Run on ordinary
stretches of 10 and 18 days, where no event is, the same estimator's interval excludes zero more than half the time
(warehouse/derived/event_study_placebo.py, from EIA-930's daily demand, read from the ERW's table; 5 in 100 would be
expected). The pages now say so in the owner's words, worked out from the test's file
(site/data/event_study_placebo.json), and the legend of the chart's dots says the same of one day's interval.

    python -m unittest tests.test_c1010_eco03 -v
"""

import datetime as dt
import html as htmllib
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import event_study_placebo as pl  # noqa: E402

EM = chr(0x2014)
VERDICT = ("This interval treats days as independent. Tested on ordinary stretches of 10 and 18 days it excludes zero more than half the time, "
           "so it is not evidence that the event moved demand.")
OLD = "The interval excludes zero"
PAGES = ("uri-2021", "covid-2020", "caiso-heat-2020", "caiso-heat-2022", "elliott-2022", "ercot-heat-2023", "cold-2025", "east-heat-2025", "cold-2026")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def the_file():
    return json.loads(src("site", "data", pl.OUT_NAME))


def node(args, env=None):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    try:
        r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs"] + args, cwd=SITE, capture_output=True, text=True, timeout=1200, encoding="utf-8", env=env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise unittest.SkipTest(f"node did not answer: {exc}")
    if r.returncode != 0:
        raise AssertionError((r.stdout + r.stderr)[-1500:])


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


class TheTestsFile(unittest.TestCase):
    def test_it_tests_stretches_of_10_and_18_days_in_the_pages_series(self):
        f = the_file()
        self.assertEqual(f["lengths"], [10, 18])
        self.assertEqual(sorted(f["grids"]), ["ciso", "erco", "isne", "miso", "nyis", "pjm", "swpp", "us48"])
        self.assertEqual((f["table"], f["spec"], f["baseline_offsets_days"], f["expected_share_pct"]), ("eia930_daily_demand", "dow_year_mean_v1", [364, 728], 5))
        self.assertEqual(len(f["event_windows_left_out"]), 9)

    def test_the_interval_excludes_zero_in_more_than_half_of_them(self):
        f = the_file()
        for n in ("10", "18"):
            a = f["by_length"][n]["all"]
            self.assertGreater(a["stretches"], 5000)
            self.assertEqual(a["stretches"], sum(g["stretches"] for g in f["by_length"][n]["grids"].values()))
            self.assertEqual(a["excludes_zero"], sum(g["excludes_zero"] for g in f["by_length"][n]["grids"].values()))
            self.assertAlmostEqual(a["share_pct"], 100 * a["excludes_zero"] / a["stretches"], delta=0.006)
            self.assertGreater(a["share_pct"], 50)
            self.assertGreater(a["apart"]["share_pct"], 50, "over stretches that do not overlap, too")
            self.assertGreater(a["apart"]["days_share_pct"], 10, "one day's interval, too, is far from 5 in 100")
            # the lead series of the nine pages: ERCOT, the Lower 48, CAISO and PJM
            for g in ("erco", "us48", "ciso", "pjm"):
                self.assertGreater(f["by_length"][n]["grids"][g]["share_pct"], 50, (n, g))

    def test_it_is_what_the_script_gives_where_the_table_is_held(self):
        folder = next((d for d in (os.environ.get("ERW_AUDIT_TABLES"), os.path.join(ROOT, "warehouse", "output")) if d and os.path.exists(os.path.join(d, pl.TABLE + ".csv"))), None)
        if not folder:
            self.skipTest("eia930_daily_demand is not held on this machine")
        f = the_file()
        _, head = pl.read(os.path.join(folder, pl.TABLE + ".csv"))
        if [h for h in head if h.startswith("# Retrieved:")] != [h for h in f["table_header"] if h.startswith("# Retrieved:")]:
            self.skipTest("the table held is a later retrieval than the file's: run the script again")
        self.assertEqual(pl.build(os.path.join(folder, pl.TABLE + ".csv"))["by_length"], f["by_length"])


class TheTestIsFair(unittest.TestCase):
    def test_on_days_that_are_independent_the_interval_excludes_zero_about_as_often_as_it_says(self):
        # made-up days, each an independent draw around one level: the interval is then close to what it says
        rng = random.Random(1010)
        start = dt.date(2019, 1, 1)
        series = {start + dt.timedelta(days=i): 1000.0 + rng.gauss(0, 50) for i in range(2600)}
        for n in (10, 18):
            got = pl.run(series, n, set())
            self.assertGreater(got["stretches"], 1500)
            self.assertLess(got["excludes_zero"] / got["stretches"], 0.15, n)
            self.assertLess(got["apart"]["days_exclude_zero"] / got["apart"]["days"], 0.15, n)

    def test_a_stretch_that_touches_an_event_window_is_left_out(self):
        events = pl.event_days()
        series = {dt.date(2019, 1, 1) + dt.timedelta(days=i): 1.0 for i in range(2900)}
        self.assertEqual(pl.stretch(series, dt.date(2021, 2, 10), 10, events), "event")        # Winter Storm Uri
        self.assertEqual(pl.stretch(series, dt.date(2022, 2, 6), 10, events), "event")         # its baseline 364 days earlier is Uri
        self.assertEqual(pl.stretch(series, dt.date(2026, 12, 20), 10, events), "gap")
        self.assertEqual(len(pl.stretch(series, dt.date(2024, 4, 1), 10, events)[0]), 30)


class ThePages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "pages.json")
            node(["scripts/c1010-events-draw.mjs", out] + list(PAGES), env=dict(os.environ, EVENTS_DRAW_UNHELD="1"))
            with open(out, encoding="utf-8") as f:
                cls.pages = json.load(f)
        for k, v in cls.pages.items():
            if "error" in v:
                raise AssertionError(f"{k}: {v['error'][:1200]}")

    def test_no_event_page_holds_the_old_verdict(self):
        self.assertEqual(sorted(self.pages), sorted(PAGES))
        for slug, v in self.pages.items():
            self.assertNotIn(OLD, v["html"], slug)
            self.assertNotIn(OLD, text(v["html"]), slug)

    def test_each_says_what_the_interval_is_worth_after_its_estimate(self):
        for slug, v in self.pages.items():
            m = re.search(r"<p[^>]*>(?:(?!</p>)[\s\S])*?Over the \d+ days of the event window(?:(?!</p>)[\s\S])*?</p>", v["html"])
            self.assertIsNotNone(m, slug)
            para = m.group(0)
            said = re.search(r'<span data-interval-verdict="half" title="([^"]+)">([\s\S]*?)</span>', para)
            self.assertIsNotNone(said, slug)
            self.assertEqual(text(said.group(2)), VERDICT, slug)
            self.assertTrue(text(para).endswith(VERDICT), slug)
            before = v["html"][:m.start()]
            self.assertEqual(before.count("<details"), before.count("</details>"), f"{slug}: the sentence stands outside a fold")

    def test_the_hover_gives_the_counts_of_the_file(self):
        f = the_file()
        a10, a18 = f["by_length"]["10"]["all"], f["by_length"]["18"]["all"]
        v = self.pages["uri-2021"]["html"]
        why = htmllib.unescape(re.search(r'data-interval-verdict="half" title="([^"]+)"', v).group(1))
        self.assertIn(f"Of {a10['stretches']:,} ordinary stretches of 10 days, {a10['share_pct']:.1f} percent excluded zero", why)
        self.assertIn(f"Of {a18['stretches']:,} ordinary stretches of 18 days, {a18['share_pct']:.1f} percent excluded zero", why)
        self.assertIn("about 5 of 100", why)

    def test_the_dots_legend_says_the_same_of_one_day(self):
        f = the_file()
        s = [f["by_length"][n]["all"]["apart"]["days_share_pct"] for n in ("10", "18")]
        lo, hi = round(min(s)), round(max(s))
        want = f"A day's interval treats days as independent too: on ordinary days it excludes zero {lo} to {hi} percent of the time, where 5 is expected, so a filled dot alone is not evidence."
        for slug, v in self.pages.items():
            m = re.search(r"<p[^>]*>Filled: the day(?:(?!</p>)[\s\S])*?</p>", v["html"])
            self.assertIsNotNone(m, slug)
            self.assertEqual(text(m.group(0)), "Filled: the day's interval excludes zero. Open: it includes zero. " + want, slug)


class TheWords(unittest.TestCase):
    """The sentence follows the file: with a file whose shares are not above half, it does not say "more than half"."""

    @classmethod
    def setUpClass(cls):
        f = the_file()
        low = json.loads(json.dumps(f))
        for n in ("10", "18"):
            a = low["by_length"][n]["all"]
            a["excludes_zero"], a["share_pct"] = round(a["stretches"] * 0.3), 30.0
            a["apart"]["days_share_pct"] = 6.0
        draws = [{"id": "as-held-clear", "component": "../components/IntervalVerdict.tsx", "name": "IntervalVerdict", "props": {"clear": True}},
                 {"id": "as-held-not-clear", "component": "../components/IntervalVerdict.tsx", "name": "IntervalVerdict", "props": {"clear": False}},
                 {"id": "low", "component": "../components/IntervalVerdict.tsx", "name": "IntervalVerdict", "props": {"clear": True, "file": low}},
                 {"id": "low-day", "component": "../components/IntervalVerdict.tsx", "name": "DayVerdict", "props": {"file": low}}]
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as fh:
                json.dump({"draws": draws}, fh)
            node(["scripts/c1010-page-draw.mjs", sp, out])
            with open(out, encoding="utf-8") as fh:
                cls.got = json.load(fh)
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k}: {str(v)[:1200]}")

    def test_as_held_it_is_the_owners_sentence(self):
        self.assertEqual(text(self.got["as-held-clear"]), VERDICT)

    def test_an_interval_that_includes_zero_is_still_said_to(self):
        self.assertEqual(text(self.got["as-held-not-clear"]),
                         "The interval includes zero: the effect cannot be told apart from the baseline days' own variation. " + VERDICT)

    def test_with_lower_shares_it_gives_them_and_claims_no_half(self):
        t = text(self.got["low"])
        self.assertNotIn("more than half", t)
        self.assertNotIn("not evidence", t)
        self.assertIn("it excludes zero 30.0 and 30.0 percent of the time; 5 percent is expected", t)
        self.assertNotIn("not evidence", text(self.got["low-day"]))


class TheSource(unittest.TestCase):
    def test_the_component_types_no_share_and_the_note_has_the_test(self):
        c = src("site", "components", "EventStudy.tsx")
        self.assertNotIn(OLD, c)
        self.assertIn("<IntervalVerdict clear={clear} />", c)
        self.assertIn("<DayVerdict />", c)
        lib = src("site", "lib", "eventplacebo.ts")
        self.assertNotRegex(lib, r"\b\d\d\.\d+\b", "no share is typed in the words' code")
        self.assertIn('import placebo from "@/data/event_study_placebo.json";', lib)
        note = " ".join(src("docs", "methods", "event_study.md").split())
        self.assertIn("## The interval tested on ordinary days (chain 1010", note)
        self.assertIn(VERDICT, note)
        for p in (("site", "components", "EventStudy.tsx"), ("site", "components", "IntervalVerdict.tsx"), ("site", "lib", "eventplacebo.ts"),
                  ("docs", "methods", "event_study.md"), ("warehouse", "derived", "event_study_placebo.py")):
            self.assertNotIn(EM, src(*p), p)


if __name__ == "__main__":
    unittest.main()
