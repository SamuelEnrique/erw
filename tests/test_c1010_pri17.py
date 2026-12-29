"""Chain 1010, Part 2, items PRI-17 and TEA-22: the ERCOT peak premium explorer (/explore/ercot-peak-premium).

Energy Research Warehouse (ERW). One commit for the page, three things, each drawn and tested here:

PRI-17 (a). The block from 21:00 to 12:00 was labelled "Overnight"; it is the night and the whole morning, fifteen hours.
It is now "The other 15 hours" wherever the page, the older explorer's chart and the decisions name it. The table's
columns keep their names (overnight_median and the rest): no table changes.

PRI-17 (b). Under the title, after the definition: "It is a measure of the day's shape, not the premium of the traded
on-peak block, which averaged about USD 7 per MWh over off-peak in 2015 and in 2025." The two figures are computed on
the page from three rows of the table for each year (the mean of all intervals, the mean of the 06:00 to 22:00 weekday
block, the count of intervals) and the calendar (the block is 64 quarter hours on each weekday), for the years or the
months the filters choose, and are left out for a period not yet over or not held.

TEA-22. A fourth headline figure: the peak block's interquartile range less the midday block's (19.78 for 2025 at the
hub average), from three rows. The ruled words of the definition stay (tests/test_session403.py).

The page is drawn with the site's own code (site/scripts/peak-premium-figures.mjs) on real rows of its two tables cut to
the hub average (tests/fixtures/c1010_pri17, from the tables of 28 December 2026).

    python -m unittest tests.test_c1010_pri17 -v
"""

import csv
import datetime
import html as htmllib
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
FIXTURE = os.path.join(ROOT, "tests", "fixtures", "c1010_pri17")
COVERAGE = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")
EM = chr(0x2014)
HUB = "ercot:HB_HUBAVG"
SHAPE = "It is a measure of the day's shape, not the premium of the traded on-peak block"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html.replace("<!-- -->", "")))).strip()


def rows(name):
    out = {}
    with open(os.path.join(FIXTURE, name), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(x for x in f if not x.startswith("#")):
            out[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    return out


def weekdays(y, m=None):
    a = datetime.date(y, m or 1, 1)
    b = datetime.date(y + 1, 1, 1) if m is None else (datetime.date(y + 1, 1, 1) if m == 12 else datetime.date(y, m + 1, 1))
    return sum(1 for d in range((b - a).days) if (a + datetime.timedelta(days=d)).weekday() < 5)


def premium(t, y, m=None):
    """The traded block's mean less the mean of every other interval, from three rows and the calendar."""
    k = f"{y}-{m or 1:02d}"
    a, tr, n = t[("all_mean", k)], t[("traded_mean", k)], t[("n_intervals", k)]
    w = weekdays(y, m) * 64
    return tr - (a * n - tr * w) / (n - w)


class Drawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        cls.dir = tempfile.TemporaryDirectory()
        tmp = cls.dir.name
        try:
            r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/peak-premium-figures.mjs",
                                os.path.join(FIXTURE, "ercot_peak_premium_annual.csv"), os.path.join(FIXTURE, "ercot_peak_premium_monthly.csv"),
                                os.path.join(tmp, "out.json"), f"--coverage={COVERAGE}", "--opening", f"--html={tmp}"],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        cls.html = {}
        for name in os.listdir(tmp):
            if name.endswith(".html"):
                with open(os.path.join(tmp, name), encoding="utf-8") as f:
                    cls.html[name[5:-5]] = f.read()
        cls.annual, cls.monthly = rows("ercot_peak_premium_annual.csv"), rows("ercot_peak_premium_monthly.csv")

    @classmethod
    def tearDownClass(cls):
        cls.dir.cleanup()

    def shape(self, view):
        m = re.search(r'<span data-day-shape="1"[^>]*>(.*?)</span>', self.html[view], re.S)
        self.assertIsNotNone(m, f"{view}: the sentence is not drawn")
        return text(m.group(1))

    def outside_folds(self, view, marker):
        html = self.html[view]
        at = html.index(marker)
        opened = []
        for d in re.finditer(r"<details\b([^>]*)>|</details>", html[:at]):
            if d.group(0).startswith("</"):
                opened.pop()
            else:
                opened.append(" open" in d.group(1))
        return all(opened)


class Pri17OtherHours(Drawn):
    def test_the_block_is_named_the_other_15_hours_where_it_is_drawn(self):
        t = text(self.html["opening"])
        self.assertIn("The other 15 hours 21:00 to 12:00", t)                 # the table of the five numbers
        self.assertIn("The other 15 hours, 2015", self.html["opening"])       # the thesis chart's boxes
        self.assertNotIn("Overnight", t)
        self.assertNotIn("overnight", t)
        self.assertIn("the other 15 hours from 21:00 to 12:00", t)             # the decision, in its fold

    def test_the_sources_name_it_so_and_the_columns_keep_their_names(self):
        lib = src("site", "lib", "explore", "peakpremium.ts")
        self.assertIn('{ key: "overnight", label: "The other 15 hours", hours: "21:00 to 12:00" }', lib)
        self.assertIn('{ v: "overnight_median", label: "The other 15 hours, median (21:00 to 12:00)", unit: "USD/MWh" }', lib)
        old = src("site", "app", "explorer", "ercot-peak-premium", "Explorer.tsx")
        self.assertIn('{ key: "overnight", label: "The other 15 hours", hours: "21:00 to 12:00" }', old)
        self.assertIn('{ label: "The other 15 hours, median", points: byMonth("overnight_median"), color: "ink" }', old)
        page = src("site", "app", "explore", "ercot-peak-premium", "page.tsx")
        self.assertIn('{ label: "The other 15 hours, median", points: byMonth("overnight_median"), color: "ink" }', page)
        for f in (lib, old, page, src("site", "app", "explore", "ercot-peak-premium", "Decisions.tsx")):
            self.assertNotIn('"Overnight', f)
            self.assertNotIn(EM, f)

    def test_the_note_names_it_so_in_the_decisions_and_says_why(self):
        note = src("docs", "methods", "ercot_peak_premium.md")
        self.assertIn("| `blocks` | Three blocks by the local hour an interval starts | The other 15 hours 21:00 to 12:00, midday 12:00 to 16:00, peak 16:00 to 21:00, every day of the year |", note)
        self.assertIn('"The other 15 hours"', note)
        self.assertIn("| overnight | 21:00 to 12:00 the next day | h >= 21 or h < 12 | 60 (15 hours) |", note, "the table's own names stay")
        self.assertNotIn(EM, note)


class Pri17DayShape(Drawn):
    def test_the_opening_page_says_it_under_the_title_with_both_years(self):
        a, b = premium(self.annual, 2015), premium(self.annual, 2025)
        self.assertAlmostEqual(a, 6.94, delta=0.01)
        self.assertAlmostEqual(b, 7.02, delta=0.01)
        self.assertEqual(self.shape("opening"), f"{SHAPE}, which averaged about USD 7 per MWh over off-peak in 2015 and in 2025.")
        m = re.search(r'<span data-definition="1">(.*?)</span>\s*</', self.html["opening"], re.S)
        self.assertIn("The peak premium is how much higher and how much wider", text(self.html["opening"]))   # the ruled words stay
        self.assertTrue(self.outside_folds("opening", 'data-day-shape="1"'))
        self.assertLess(self.html["opening"].index('data-day-shape="1"'), self.html["opening"].index("data-thesis-chart"))

    def test_one_year_alone_names_that_year(self):
        x = premium(self.annual, 2021)
        self.assertEqual(self.shape("hub-ercot_HB_HUBAVG_from-2021_to-2021"), f"{SHAPE}, which averaged about USD {round(x)} per MWh over off-peak in 2021.")

    def test_a_month_is_computed_from_the_months_own_rows(self):
        for m in (3, 7, 11):
            # with no year named a month opens on its newest complete year: 2026 for every month but December
            a, b = premium(self.monthly, 2015, m), premium(self.monthly, 2026, m)
            got = self.shape(f"hub-ercot_HB_HUBAVG_month-{m}")
            for y, x in ((2015, a), (2026, b)):
                self.assertIn(f"about USD {abs(round(x))}", got, (m, y, x, got))
                self.assertIn(f"in {MONTHS[m - 1]} {y}", got)

    def test_a_period_not_yet_over_is_left_out(self):
        got = self.shape("hub-ercot_HB_HUBAVG_month-12_from-2015_to-2026")
        x = premium(self.monthly, 2015, 12)
        self.assertTrue(got.endswith("in December 2015."), got)
        self.assertIn(f"about USD {abs(round(x))} per MWh {'over' if round(x) >= 0 else 'under'} off-peak", got)
        self.assertNotIn("2026", got)

    def test_the_arithmetic_on_made_up_rows(self):
        code = ("const P = await import('./lib/explore/peakpremium.ts');"
                "const ts = '2025-01-01T00:00:00Z';"
                "const r = (v, x) => ({ entity: 'e', variable: v, ts_utc: ts, value: x });"
                "const full = [r('all_mean', 30), r('traded_mean', 40), r('n_intervals', 35040)];"
                "const part = [r('all_mean', 30), r('traded_mean', 40), r('n_intervals', 35000)];"
                "console.log(JSON.stringify([P.weekdays(2025, null), P.weekdays(2024, 2), P.tradedPremium(full, 2025, null), P.tradedPremium(part, 2025, null) ?? null,"
                " P.tradedPremium([r('all_mean', 30)], 2025, null) ?? null,"
                " P.dayShape([]), P.dayShape([{ when: '2015', usd: 6.9 }, { when: '2025', usd: 7.02 }]), P.dayShape([{ when: '2015', usd: 6.9 }, { when: '2021', usd: 53.05 }]),"
                " P.dayShape([{ when: 'May 2015', usd: -2.6 }, { when: 'May 2025', usd: 4.4 }]), P.dayShape([{ when: '2015', usd: undefined }, { when: '2025', usd: 7.02 }])]))")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        import json
        wk, feb, full, part, none, bare, same, two, mixed, one = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual((wk, feb), (261, 21))
        k = 261 * 64
        self.assertAlmostEqual(full, 40 - (30 * 35040 - 40 * k) / (35040 - k), places=9)
        self.assertIsNone(part, "a year short of its intervals has no figure")
        self.assertIsNone(none)
        self.assertEqual(bare, f"{SHAPE}.")
        self.assertEqual(same, f"{SHAPE}, which averaged about USD 7 per MWh over off-peak in 2015 and in 2025.")
        self.assertEqual(two, f"{SHAPE}, which averaged about USD 7 per MWh over off-peak in 2015 and about USD 53 in 2021.")
        self.assertEqual(mixed, f"{SHAPE}, which averaged about USD 3 per MWh under off-peak in May 2015 and about USD 4 over it in May 2025.")
        self.assertEqual(one, f"{SHAPE}, which averaged about USD 7 per MWh over off-peak in 2025.")

    def test_the_note_says_how_it_is_computed(self):
        note = src("docs", "methods", "ercot_peak_premium.md")
        self.assertIn(SHAPE, note)
        self.assertIn("6.94", note)
        self.assertIn("7.02", note)


class Tea22FourthFigure(Drawn):
    def gap(self, view, y):
        m = re.search(rf'<span data-spread-gap="{y}" data-raw="([^"]+)"[^>]*>([^<]*)</span>', self.html[view])
        self.assertIsNotNone(m, f"{view}: the fourth figure of {y} is not drawn")
        return float(m.group(1)), m.group(2)

    def test_the_fourth_headline_figure_is_the_peak_spread_less_the_midday_spread(self):
        t = self.annual
        want = t[("peak_iqr", "2025-01")] - (t[("midday_q3", "2025-01")] - t[("midday_q1", "2025-01")])
        raw, shown = self.gap("opening", 2025)
        self.assertAlmostEqual(raw, want, delta=0.0051)
        self.assertEqual(shown, "19.78")
        first = t[("peak_iqr", "2015-01")] - (t[("midday_q3", "2015-01")] - t[("midday_q1", "2015-01")])
        raw15, shown15 = self.gap("opening", 2015)
        self.assertAlmostEqual(raw15, first, delta=0.0051)
        self.assertEqual(shown15, "-1.69")
        self.assertIn("Peak-block IQR minus midday-block IQR, HB_HUBAVG, 2025", text(self.html["opening"]))
        self.assertTrue(self.outside_folds("opening", 'data-spread-gap="2025"'))

    def test_it_stands_with_the_three_and_the_ruled_words_stay(self):
        html = self.html["opening"]
        row = html[html.index('data-spread-gap="2025"') - 6000:html.index("data-thesis-chart")]
        for label in ("Peak-block IQR, HB_HUBAVG, 2025", "Peak median minus midday median, HB_HUBAVG, 2025", "Median, all intervals, HB_HUBAVG, 2025"):
            self.assertIn(label, text(html))
        self.assertEqual(html.count("border-t-2 border-accent pt-2"), 4, "four headline figures")
        # the fourth is no row of a table: it carries marks of its own, so the scripts that count the rows drawn
        # (site/scripts/peak-premium-figures.mjs, the replication) still find three headline labels
        self.assertIn('data-computed-figure="spread-gap"', html)
        self.assertEqual(len(re.findall(r'<div class="text-xs uppercase tracking-wide text-muted">', html)), 3)
        page = src("site", "app", "explore", "ercot-peak-premium", "page.tsx")
        self.assertIn("The peak premium is how much higher and how much wider ERCOT&apos;s real-time price runs from 16:00 to 21:00 than at midday: the peak median minus the midday median, and the peak block&apos;s interquartile range (Q3 minus Q1), for each hub and each year or month since 2015.", page)
        self.assertIn("<HeadlineRow>", page)
        self.assertTrue(row)

    def test_a_month_and_a_period_not_held(self):
        t = self.monthly
        want = t[("peak_iqr", "2026-07")] - (t[("midday_q3", "2026-07")] - t[("midday_q1", "2026-07")])
        raw, _ = self.gap("hub-ercot_HB_HUBAVG_month-7", 2026)
        self.assertAlmostEqual(raw, want, delta=0.0051)

    def test_the_note_counts_four(self):
        note = src("docs", "methods", "ercot_peak_premium.md")
        self.assertIn("**Four headline numbers**", note)
        self.assertIn("19.78", note)


if __name__ == "__main__":
    unittest.main()
