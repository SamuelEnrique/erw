"""Chain 1010, Part 2, the page /curtailment: four sentences, one test class each (PRI-04, PRI-09, PRI-10, PRI-13).

Energy Research Warehouse (ERW). Each sentence is drawn by the page's own code on the committed files (no build, no
network), read as a visitor meets it, found outside any closed fold, and its figures are worked out again here from the
page's files, apart from the page's code. No figure of the four is typed in the page.

  PRI-04  "What it is worth", California: the mean price of "the hours with any curtailment" is close to the mean of
          every hour because CAISO's hourly file shows some curtailment in most hours; the figure weighted by the
          energy curtailed stands beside it.
  PRI-09  Texas, under "Below and above the limit": solar cannot run above its limit; the two hourly series sit some
          minutes apart, and lined up the share held back is lower.
  PRI-10  "What it is worth", Texas: the same hours at the West hub.
  PRI-13  California's share of available output from January 2026 rests on Today's Outlook; what the month would
          read on the Daily Renewable Report's own output (site/data/curtailment/caiso_checks.json, written by
          warehouse/derived/curtailment_caiso_checks.py from the daily table).

    python -m unittest tests.test_c1010_pri04 -v
"""

import calendar
import csv
import html as htmllib
import json
import os
import re
import subprocess
import tempfile
import unittest
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
DATA = os.path.join(SITE, "data", "curtailment")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def data(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def two(v):
    return f"{v:,.2f}"


def month_name(m):
    return f"{MONTHS[int(m[5:7]) - 1]} {m[:4]}"


def usd(v):
    a, s = abs(v), "-" if v < 0 else ""
    if a >= 1e9:
        return f"{s}{a / 1e9:.2f} billion"
    if a >= 1e6:
        return f"{s}{a / 1e6:.1f} million"
    return f"{s}{round(a):,}"


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))


def block(html, attr):
    """The text of the element that carries the attribute (a span with no span of the same kind inside it)."""
    m = re.search(r"<span[^>]*\b" + re.escape(attr) + r'="[^"]*"[^>]*>(.*?)</span>(?=\s*(?:</|<span data-|$))', html, re.S)
    if not m:
        m = re.search(r"<span[^>]*\b" + re.escape(attr) + r'="[^"]*"[^>]*>(.*?)</span>', html, re.S)
    return None if not m else text(m.group(1)).strip().replace(" ,", ",")     # a hover's own span ends before its comma


def in_closed_fold(html, attr):
    """True when the element stands inside a <details> that is not open."""
    i = html.find(attr + '="')
    if i < 0:
        raise AssertionError(f"{attr} is not drawn")
    depth = []
    for m in re.finditer(r"<details\b([^>]*)>|</details>", html[:i]):
        if m.group(0).startswith("</"):
            depth.pop()
        else:
            depth.append(" open" in m.group(1))
    return any(not is_open for is_open in depth)


_DRAWN = {}


def drawn():
    if _DRAWN:
        return _DRAWN
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    draws = [{"id": "year", "page": "../app/curtailment/page.tsx", "query": {}},
             {"id": "april", "page": "../app/curtailment/page.tsx", "query": {"period": "2026-04"}},
             {"id": "y2024", "page": "../app/curtailment/page.tsx", "query": {"period": "2024"}},
             {"id": "texas", "page": "../app/curtailment/page.tsx", "query": {"grid": "ercot"}}]
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        with open(out, encoding="utf-8") as f:
            got = json.load(f)
    for k, v in got.items():
        if isinstance(v, dict):
            raise AssertionError(f"{k}: {v['error']}")
    _DRAWN.update(got)
    return _DRAWN


class Pri04AnyHours(unittest.TestCase):
    """The flat load's price, California: how many hours hold any curtailment, and the energy-weighted figure."""

    def side(self):
        w = data("worth.json")["grids"]["caiso"]
        return w["hubs"][w["main_hub"]]["rt"]

    def test_the_newest_year_says_the_share_of_hours_and_the_weighted_price(self):
        side = self.side()
        year = max(y for y, v in side["years"].items() if "usd_per_mwh_curtailed" in v)
        v = side["years"][year]
        pct = round(100 * v["hours_curtailed_priced"] / v["hours_priced"])
        small = data("caiso_checks.json")["small_hours"]["years"][year]
        self.assertEqual(small["months"], v["months"], "the small hours are counted over the months the worth is")
        self.assertGreaterEqual(5 * small["hours_small"], small["hours_any"], "under 1 MWh in a fifth or more of the hours: the page may say often")
        self.assertGreaterEqual(pct, 75)
        want = (f"CAISO's hourly file shows some curtailment, often under 1 MWh, in {pct} percent of the hours of {year}, so this is close to the price of every hour. "
                f"Weighted by the energy curtailed it is {two(v['usd_per_mwh_curtailed'])}.")
        html = drawn()["year"]
        self.assertEqual(block(html, "data-any-hours"), want)
        self.assertFalse(in_closed_fold(html, "data-any-hours"))
        # the count behind "often" is on hover, from the file
        self.assertIn(f"{small['hours_small']:,} of the {small['hours_any']:,} hours with any curtailment held under 1 MWh", htmllib.unescape(html))

    def test_a_year_of_the_five_minute_record_says_neither_hourly_nor_close(self):
        v = self.side()["years"]["2024"]
        pct = round(100 * v["hours_curtailed_priced"] / v["hours_priced"])
        self.assertLess(pct, 75)
        want = f"CAISO's file shows some curtailment in {pct} percent of the hours of 2024. Weighted by the energy curtailed it is {two(v['usd_per_mwh_curtailed'])}."
        self.assertEqual(block(drawn()["y2024"], "data-any-hours"), want)

    def test_a_month_with_few_small_hours_does_not_say_often(self):
        m = "2026-04"
        v = self.side()["months"][m]
        small = data("caiso_checks.json")["small_hours"]["months"][m]
        self.assertLess(5 * small["hours_small"], small["hours_any"])
        got = block(drawn()["april"], "data-any-hours")
        pct = round(100 * v["hours_curtailed_priced"] / v["hours_priced"])
        self.assertTrue(got.startswith(f"CAISO's hourly file shows some curtailment in {pct} percent of the hours of April 2026"), got)
        self.assertNotIn("often", got)
        self.assertTrue(got.endswith(f"Weighted by the energy curtailed it is {two(v['usd_per_mwh_curtailed'])}."), got)

    def test_no_figure_is_typed(self):
        s = src("site", "app", "curtailment", "Sections.tsx")
        self.assertNotIn("81 percent", s)
        self.assertNotIn("-4.33", s)
        self.assertNotIn(EM, s)


def slid(hours, counted, fuel, tau):
    below = lim = sq = 0.0
    for i, h in enumerate(hours):
        if not counted(h):
            continue
        j = i + 1 if tau >= 0 else i - 1
        o = hours[j] if 0 <= j < len(hours) else None
        if o is not None:
            gap = abs((datetime.strptime(o["ts"], "%Y-%m-%dT%H:%M:%SZ") - datetime.strptime(h["ts"], "%Y-%m-%dT%H:%M:%SZ")).total_seconds())
            if gap != 3600:
                o = None
        nxt = o or h
        a = abs(tau)
        limit = (1 - a) * h[f"{fuel}_hsl"] + a * nxt[f"{fuel}_hsl"]
        g = h[f"{fuel}_gen"]
        below += max(0.0, limit - g)
        lim += limit
        sq += (limit - g) ** 2
    return 100 * below / lim, sq


class Pri09LinedUp(unittest.TestCase):
    """Texas: solar's limit and output read some minutes apart; lined up, less is held back."""

    def worked(self):
        f = data("ercot.json")
        counted = lambda h: f["days"].get(h["local"][:10], {}).get("whole") is True  # noqa: E731
        out = {}
        for fuel in ("solar", "wind"):
            best, least = 0, None
            for m in range(-30, 31):
                _, sq = slid(f["hours"], counted, fuel, m / 60)
                if least is None or sq < least:
                    best, least = m, sq
            out[fuel] = {"minutes": best, "as": slid(f["hours"], counted, fuel, 0)[0], "lined": slid(f["hours"], counted, fuel, best / 60)[0]}
        return f, out

    def test_the_sentence_under_the_chart(self):
        f, w = self.worked()
        # the share with no slide is the file's own, so the slide is the only thing that moves it
        self.assertAlmostEqual(w["solar"]["as"], f["window"]["solar"]["share_pct"], delta=0.011)
        self.assertAlmostEqual(w["wind"]["as"], f["window"]["wind"]["share_pct"], delta=0.011)
        self.assertGreater(abs(w["solar"]["minutes"]), 5)
        self.assertLess(w["solar"]["lined"], w["solar"]["as"] - 0.5)
        html = drawn()["texas"]
        got = block(html, "data-lined-up")
        self.assertIsNotNone(got, "the sentence is not drawn")
        m = re.fullmatch(r"Solar cannot run above its limit\. The two series look about (\d+) minutes apart\. Lined up, solar held back is ([\d.]+) percent of the limit, not ([\d.]+); wind (does not move|reads ([\d.]+), not ([\d.]+))\.", got)
        self.assertIsNotNone(m, got)
        self.assertEqual(int(m.group(1)), abs(w["solar"]["minutes"]))
        self.assertAlmostEqual(float(m.group(2)), w["solar"]["lined"], delta=0.011)
        self.assertEqual(m.group(3), two(f["window"]["solar"]["share_pct"]))
        moves = abs(w["wind"]["lined"] - f["window"]["wind"]["share_pct"]) >= 0.05
        self.assertEqual(m.group(4) != "does not move", moves)
        self.assertFalse(in_closed_fold(html, "data-lined-up"))

    def test_it_stands_under_the_chart_of_below_and_above(self):
        t = text(drawn()["texas"])
        i, j, k = t.find("Below and above the limit, by hour of the day"), t.find("Solar cannot run above its limit."), t.find("ERCOT: wind and solar output below the High Sustained Limit by day")
        self.assertTrue(0 <= i < j < k, (i, j, k))

    def test_no_figure_is_typed(self):
        s = src("site", "app", "curtailment", "Sections.tsx")
        for typed in ("12 minutes", "5.75", "6.98"):
            self.assertNotIn(typed, s)


class Pri10WestHub(unittest.TestCase):
    """Texas: the same hours at the West hub's prices."""

    def test_the_sentence_beside_the_hub_average(self):
        g = data("worth.json")["grids"]["ercot"]
        self.assertNotEqual(g["main_hub"], "HB_WEST")
        main, west = g["hubs"][g["main_hub"]]["rt"]["window"], g["hubs"]["HB_WEST"]["rt"]["window"]
        self.assertEqual(main["hours_priced"], west["hours_priced"], "the same hours")
        html = drawn()["texas"]
        self.assertEqual(block(html, "data-west-hub"), f"At the West hub, nearer to where most of it was, the same hours are worth USD {usd(west['value_usd'])}.")
        self.assertFalse(in_closed_fold(html, "data-west-hub"))
        t = text(html)
        i, j = t.find(f"Output below the limit at {'HB HUBAVG'} prices"), t.find("At the West hub, nearer to where most of it was")
        self.assertTrue(0 <= i < j < i + 600, (i, j))

    def test_no_figure_is_typed(self):
        s = src("site", "app", "curtailment", "Sections.tsx")
        west = data("worth.json")["grids"]["ercot"]["hubs"]["HB_WEST"]["rt"]["window"]["value_usd"]
        self.assertNotIn(usd(west), s)


def table_share(path, month):
    """The month's share on the Daily Renewable Report's own output, straight from the daily table."""
    by = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"] == "caiso:ISO" and r["ts_utc"].startswith(month) and r["source"] == "caiso:daily_renewable_report":
                by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = float(r["value"])
    need = ("curtailed_solar_mwh", "curtailed_wind_mwh", "solar_generation_mwh", "wind_generation_mwh")
    both = [d for d in by if all(v in by[d] for v in need)]
    cur = sum(by[d][v] for d in both for v in need[:2])
    out = sum(by[d][v] for d in both for v in need[2:])
    return len(both), 100 * cur / (cur + out)


class Pri13ReportShare(unittest.TestCase):
    """California from January 2026: the share on the Daily Renewable Report's own output, beside the page's."""

    def test_april_2026(self):
        f = data("caiso_checks.json")["report_share"]
        r = f["months"]["2026-04"]
        self.assertEqual(r["days_in_month"], calendar.monthrange(2026, 4)[1])
        self.assertLess(r["days_held"], r["days_in_month"])
        self.assertAlmostEqual(r["share_pct"], 100 * r["curtailed_mwh"] / (r["curtailed_mwh"] + r["output_mwh"]), delta=0.006)
        page = data("shares.json")["grids"]["caiso"]["months"]["2026-04"]["share_pct"]
        self.assertGreater(r["share_pct"], page, "the report's output is the lower of the two, so its share is the higher")
        want = (f"From January 2026 the output here is CAISO's Today's Outlook. On its Daily Renewable Report, held for {r['days_held']} of the month's {r['days_in_month']} days, "
                f"April 2026 would read {two(r['share_pct'])} percent.")
        html = drawn()["april"]
        self.assertEqual(block(html, "data-report-share"), want)
        self.assertFalse(in_closed_fold(html, "data-report-share"))
        t = text(html)
        i, j = t.find("Share of available output, April 2026"), t.find("From January 2026 the output here")
        self.assertTrue(0 <= i < j < i + 400, (i, j))

    def test_the_year_names_its_days_and_months(self):
        f = data("caiso_checks.json")["report_share"]
        y = f["years"]["2026"]
        self.assertEqual(y["days_held"], sum(m["days_held"] for k, m in f["months"].items() if k.startswith("2026")))
        # the page's own year is the months of the shares file, so the sentence is summed over those months and no other
        ms = sorted(m for m in data("shares.json")["grids"]["caiso"]["months"] if m.startswith("2026-"))
        self.assertTrue(ms and all(m in f["months"] for m in ms))
        rs = [f["months"][m] for m in ms]
        cur, out = sum(r["curtailed_mwh"] for r in rs), sum(r["output_mwh"] for r in rs)
        html = drawn()["year"]
        self.assertEqual(block(html, "data-report-share"),
                         f"From January 2026 the output here is CAISO's Today's Outlook. On its Daily Renewable Report, held for {sum(r['days_held'] for r in rs)} of the "
                         f"{sum(r['days_in_month'] for r in rs)} days of {month_name(ms[0])} to {month_name(ms[-1])}, 2026 would read {two(100 * cur / (cur + out))} percent.")
        self.assertFalse(in_closed_fold(html, "data-report-share"))

    def test_a_year_before_2026_says_nothing_of_it(self):
        self.assertNotIn("data-report-share", drawn()["y2024"])

    def test_the_file_is_the_table(self):
        tables = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
        path = os.path.join(tables, "caiso_curtailment_daily.csv")
        if not os.path.exists(path):
            self.skipTest("the daily table is not on this machine")
        days, share = table_share(path, "2026-04")
        r = data("caiso_checks.json")["report_share"]["months"]["2026-04"]
        self.assertEqual(days, r["days_held"])
        self.assertAlmostEqual(share, r["share_pct"], delta=0.006)

    def test_no_figure_is_typed_and_the_file_is_small(self):
        for p in (("site", "app", "curtailment", "Sections.tsx"), ("site", "app", "curtailment", "page.tsx")):
            self.assertNotIn("18.97", src(*p))
        self.assertLess(os.path.getsize(os.path.join(DATA, "caiso_checks.json")), 50_000)
        self.assertNotIn(EM, src("warehouse", "derived", "curtailment_caiso_checks.py"))


if __name__ == "__main__":
    unittest.main()
