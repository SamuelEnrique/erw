"""Chain 1010, item ECO-01 (the words part): California's growth of demand, and beside it the growth without the power
its batteries draw to charge.

Energy Research Warehouse (ERW). EIA's demand for California counts the batteries' charging, so its growth since 2019
(+4.45 percent to 2025, the page's headline, kept) holds the growth of the battery fleet. The page prints beside it:
"Without the power its batteries draw to charge: -2.14 percent." The figure is the page's own: with D a year's average
demand in the demand growth file and C the year's mean charging in the charging file (CAISO's supply by fuel, the
batteries' hours below zero), 100 * ((D - C) of the year / (D - C) of 2019 - 1). This test works it out again from the
two committed files, holds the small script that counts the charging to a fixture, and reads the pages as drawn.

The demand growth table itself is to carry the figure (warehouse/derived/demand_growth.py): needs rebuild.

    python -m unittest tests.test_c1010_eco01 -v
"""

import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
SENTENCE = "Without the power its batteries draw to charge: {} percent."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def files():
    return json.loads(src("site", "data", "demand_growth.json")), json.loads(src("site", "data", "demand_growth_charging.json"))


def less(year):
    """The growth since the base year with the charging taken off both years, percent, as the page rounds it."""
    g, c = files()
    a, base = g["areas"]["CISO"]["years"], str(g["base"])
    then = a[str(year)]["avg_demand_mw"] - c["years"][str(year)]["charging_mw"]
    first = a[base]["avg_demand_mw"] - c["years"][base]["charging_mw"]
    return round(100 * (then / first - 1), 2)


def signed(v):
    return f"{'+' if v > 0 else ''}{v:,.2f}"


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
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
            return json.load(f)


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))


class TheFigure(unittest.TestCase):
    def test_it_is_minus_2_14_within_0_05(self):
        g, c = files()
        self.assertEqual(g["last_year"], 2025)
        self.assertAlmostEqual(less(2025), -2.14, delta=0.05)
        # the headline it stands beside is the table's own
        self.assertEqual(g["areas"]["CISO"]["years"]["2025"]["avg_demand_growth_since_2019_pct"], 4.45)

    def test_the_charging_file(self):
        g, c = files()
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "demand_growth_charging.json")), 100_000)
        for y in range(g["base"], g["last_year"] + 1):
            r = c["years"][str(y)]
            self.assertGreaterEqual(r["hours"], c["near_year"] * r["hours_in_year"], y)
            self.assertGreaterEqual(r["charging_mw"], 0, y)
        self.assertEqual([t["table"] for t in c["tables"]], ["caiso_fuel_supply_history", "caiso_fuel_supply"])
        self.assertTrue(all(t["said"] for t in c["tables"]))
        self.assertNotIn(EM, json.dumps(c, ensure_ascii=False))


class TheScript(unittest.TestCase):
    """The script that counts the charging, on a made-up table of a few hours (no figure of a real table is here)."""

    def run_on(self, rows_old, rows_new):
        head = "# Energy Research Warehouse (ERW): a test's fixture\n# Source: a test\n# Retrieved: a test\nentity,variable,ts_utc,value,unit\n"
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "site", "data"))
            for name, rows in (("caiso_fuel_supply_history", rows_old), ("caiso_fuel_supply", rows_new)):
                with open(os.path.join(tmp, name + ".csv"), "w", encoding="utf-8", newline="") as f:
                    f.write(head + "".join(f"{e},{v},{t},{x},MW\n" for e, v, t, x in rows))
            r = subprocess.run([sys.executable, os.path.join(ROOT, "warehouse", "derived", "demand_growth_charging.py"), "--in-dir", tmp,
                                "--site-dir", os.path.join(tmp, "site")], capture_output=True, text=True, timeout=120)
            path = os.path.join(tmp, "site", "data", "demand_growth_charging.json")
            return r, (json.load(open(path, encoding="utf-8")) if os.path.exists(path) else None)

    def test_the_mean_is_of_the_hours_below_zero_with_the_sign_turned(self):
        import datetime as dt
        from zoneinfo import ZoneInfo
        start = dt.datetime(2021, 1, 1, tzinfo=dt.timezone.utc)
        whole = [start + dt.timedelta(hours=i) for i in range(8760)]                                  # every hour of 2021 (UTC)
        short = [dt.datetime(2022, m, d, h, tzinfo=dt.timezone.utc) for m in range(1, 13) for d in range(1, 29) for h in range(12, 24)]
        stamp = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")
        value = {t: (-100.0 if i % 4 == 0 else 50.0) for i, t in enumerate(whole + short)}
        old = [("caiso:ISO", "batteries_mw", stamp(t), v) for t, v in value.items()]
        old += [("caiso:ISO", "solar_mw", stamp(whole[0]), -999.0), ("caiso:OTHER", "batteries_mw", stamp(whole[1]), -999.0)]
        value[whole[5000]] = -9000.0
        new = [("caiso:ISO", "batteries_mw", stamp(whole[5000]), -9000.0)]  # an hour both tables hold is the newer one's
        r, out = self.run_on(old, new)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        mine = [(-v if v < 0 else 0.0) for t, v in value.items() if t.astimezone(ZoneInfo("America/Los_Angeles")).year == 2021]
        self.assertEqual(out["years"]["2021"], {"charging_mw": round(sum(mine) / len(mine), 1), "hours": len(mine), "hours_in_year": 8760})
        self.assertGreater(out["years"]["2021"]["charging_mw"], 25.0)
        # half of 28 days a month is under 95 of 100 of the year's hours: not a whole year, so no page reads it
        self.assertIn("2022", out["not_whole"])
        self.assertNotIn("2022", out["years"])
        self.assertIn("2020", out["not_whole"])

    def test_nothing_is_written_without_the_batteries_hours(self):
        r, out = self.run_on([("caiso:ISO", "solar_mw", "2021-01-01T00:00:00Z", 1.0)], [("caiso:ISO", "batteries_mw", "2021-01-01T00:00:00Z", 1.0)])
        self.assertNotEqual(r.returncode, 0)
        self.assertIsNone(out)


class ThePages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got = draw([
            {"id": "caiso", "page": "../app/demand/page.tsx", "query": {"area": "caiso"}},
            {"id": "ercot", "page": "../app/demand/page.tsx", "query": {"area": "ercot"}},
            {"id": "explorer", "component": "../app/explore/demand-growth/Charging.tsx", "name": "CaliforniaCharging", "props": {"windows": [], "unread": None}},
        ])
        cls.words = SENTENCE.format(signed(less(2025)))

    def test_the_summary_keeps_the_headline_and_prints_the_figure_beside_it(self):
        page = self.got["caiso"]
        self.assertIsInstance(page, str, page)
        self.assertIn('data-n="sum|avg_growth">+4.45<', page)
        self.assertIn('data-n="head|avg_growth">+4.45<', page)
        summary = text(page[page.index('data-summary="1"'):page.index("</p>", page.index('data-summary="1"'))])
        self.assertIn(self.words, summary)
        self.assertLess(summary.index("+4.45"), summary.index(self.words))
        self.assertNotIn(EM, page)

    def test_the_ranking_prints_it_beside_californias_row(self):
        for view in ("caiso", "ercot"):
            page = self.got[view]
            ranking = text(page[page.index('id="ranking"'):])
            self.assertIn(self.words, ranking[:6000], view)
        self.assertEqual(self.got["caiso"].count('data-less-charging="rank"'), 1)

    def test_another_grids_summary_does_not_carry_it(self):
        page = self.got["ercot"]
        summary = text(page[page.index('data-summary="1"'):page.index("</p>", page.index('data-summary="1"'))])
        self.assertNotIn("batteries", summary)

    def test_the_explorer_draws_every_whole_year(self):
        block = self.got["explorer"]
        self.assertIsInstance(block, str, block)
        g, _ = files()
        years = [y for y in range(g["base"] + 1, g["last_year"] + 1)]
        self.assertEqual([int(y) for y in re.findall(r'data-charging-year="(\d{4})"', block)], years)
        for y in years:
            self.assertIn(f'data-charging-year-less="{y}">{signed(less(y))}<', block, y)
            grew = g["areas"]["CISO"]["years"][str(y)]["avg_demand_growth_since_2019_pct"]
            self.assertIn(f'data-charging-year-growth="{y}">{signed(grew)}<', block, y)
        self.assertNotIn("so no whole year is given without the charging", text(block))
        self.assertNotIn("so no whole year is given without the charging", src("site", "app", "explore", "demand-growth", "Charging.tsx"))

    def test_no_figure_is_typed(self):
        for rel in (("site", "app", "demand", "page.tsx"), ("site", "app", "explore", "demand-growth", "Charging.tsx"), ("site", "lib", "demandgrowth.ts")):
            code = src(*rel)
            for typed in ("2.14", "1,621", "1621.3"):
                self.assertNotIn(typed, code, rel)


if __name__ == "__main__":
    unittest.main()
