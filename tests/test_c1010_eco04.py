"""Chain 1010, item ECO-04 (the words part): the weather view of the demand page reads California apart, without the
power its batteries draw to charge.

Energy Research Warehouse (ERW). EIA's demand for California counts the batteries' charging; the fit is made on 2019 to
2021, when the fleet was small; so the fleet's growth landed in the part the temperature does not explain and the first
sentence counted California among the grids that grew by more than the temperature explains (5 of 7 in 2025). Now the
first sentence counts the six other grids (4 in 2025) and California has its own sentence: "California's remainder is
the charging of its batteries, which EIA counts as demand. Without it the 2025 figure is -1.8 percent, give or take 2.8,
which is not a finding." The two numbers are the page's own, from site/data/demand_weather_charging.json, which
warehouse/derived/demand_weather_charging.py writes from the same fit with the charging taken off hour by hour first.

The table itself still holds California on EIA's demand as printed (warehouse/derived/demand_weather.py): needs rebuild.

    python -m unittest tests.test_c1010_eco04 -v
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
FIGURES = {"energy": "energy", "summer": "summer_peak", "winter": "winter_peak", "night": "overnight_min"}
CHARGING = "California's remainder is the charging of its batteries, which EIA counts as demand."
APART = "California is read apart, because EIA counts the charging of its batteries as demand."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def files():
    return json.loads(src("site", "data", "demand_weather.json")), json.loads(src("site", "data", "demand_weather_charging.json"))


def one(v):
    return f"{v:,.1f}"


def signed(v):
    return f"{'+' if v > 0 else ''}{one(v)}"


def js_round(v):
    """One decimal as the page's toLocaleString gives it: half away from zero on the decimal expansion."""
    return float(f"{v:.6f}")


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
    t = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))
    return re.sub(r" ([,.;:)])", r"\1", t).replace("( ", "(")


def summary(html):
    m = re.search(r'data-summary="1">([\s\S]*?)</p>', html)
    return text(m.group(1)).strip() if m else ""


def marked(html):
    return dict(re.findall(r'<span data-n="([^"]+)">([^<]*)</span>', html))


class TheFile(unittest.TestCase):
    def test_2025_is_minus_1_8_give_or_take_2_8_and_not_a_finding(self):
        _, c = files()
        g = c["years"]["2025"]["energy"]
        self.assertEqual((signed(js_round(g["unexplained_pct"])), one(js_round(g["uncertainty_pct"])), g["finding"]), ("-1.8", "2.8", False))
        # the rule for a finding is the table's own: larger than its give or take
        for y, row in c["years"].items():
            for m, f in row.items():
                if f and f["uncertainty_pct"] is not None:
                    self.assertEqual(f["finding"], abs(f["unexplained_pct"]) > f["uncertainty_pct"] and not f.get("outside"), (y, m))

    def test_it_is_one_reading_with_the_sites_copy_of_the_table(self):
        w, c = files()
        self.assertEqual(c["grid"], "CISO")
        self.assertTrue(c["same_as_site"])
        self.assertEqual(c["site_file_built_at"], w["built_at"], "one of the two files was rebuilt without the other")
        self.assertEqual(c["through"], w["through"])
        self.assertEqual(sorted(c["years"]), sorted(w["grids"]["CISO"]["years"]))
        self.assertEqual(c["train"], w["train"])
        h = c["hours"]
        self.assertEqual(h["charging_held"] + h["hours_kept"], h["demand"])
        self.assertLess(h["hours_kept"], 0.02 * h["demand"])

    def test_the_charging_lowers_the_years_energy_and_leaves_the_summer_peak(self):
        w, c = files()
        for y, row in c["years"].items():
            p = w["grids"]["CISO"]["years"][y]
            self.assertLess(row["energy"]["unexplained_pct"], p["energy"]["unexplained_pct"], y)
            self.assertLess(abs(row["summer_peak"]["unexplained_pct"] - p["summer_peak"]["unexplained_pct"]), 0.1, y)


class TheScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import demand_weather_charging as mod
        cls.mod = mod

    def test_it_reads_californias_demand_and_the_charging_from_tables(self):
        with tempfile.TemporaryDirectory() as tmp:
            head = "# Source: a fixture\n# Retrieved: 2026-12-29T00:00:00Z\nentity,variable,ts_utc,value,unit\n"
            with open(os.path.join(tmp, "eia930_ba_demand_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write(head + "eia930:CISO,demand_mw,2025-01-01T08:00:00Z,25000,MW\neia930:CISO,demand_forecast_mw,2025-01-01T08:00:00Z,1,MW\n"
                        "eia930:ERCO,demand_mw,2025-01-01T08:00:00Z,50000,MW\neia930:CISO,demand_mw,2025-01-01T09:00:00Z,,MW\neia930:CISO,demand_mw,2025-01-01T10:00:00Z,26000,MW\n")
            for name, rows in (("caiso_fuel_supply_history", "caiso:ISO,batteries_mw,2025-01-01T08:00:00Z,-1500,MW\ncaiso:ISO,batteries_mw,2025-01-01T10:00:00Z,700,MW\n"),
                               ("caiso_fuel_supply", "caiso:ISO,batteries_mw,2025-01-01T08:00:00Z,-2000,MW\ncaiso:ISO,solar_mw,2025-01-01T08:00:00Z,9,MW\n")):
                with open(os.path.join(tmp, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
                    f.write(head + rows)
            demand, said = self.mod.read_demand(os.path.join(tmp, "eia930_ba_demand_hourly.csv"))
            charging, tables = self.mod.read_charging(tmp)
        self.assertEqual([round(v) for v in demand], [25000, 26000])
        self.assertEqual(said, ["Source: a fixture", "Retrieved: 2026-12-29T00:00:00Z"])
        # an hour in both tables is the newer one's; a discharging hour is no charging
        self.assertEqual([float(v) for v in charging], [2000.0, 0.0])
        self.assertEqual([t["table"] for t in tables], ["caiso_fuel_supply_history", "caiso_fuel_supply"])

    def test_it_stops_when_its_reading_is_not_the_sites(self):
        w, c = files()
        same = {y: {m: (dict(g) if g else None) for m, g in row.items()} for y, row in w["grids"]["CISO"]["years"].items()}
        self.assertEqual(self.mod.same_as_site(same, w), [])
        same["2025"]["energy"]["unexplained_pct"] += 0.01
        off = self.mod.same_as_site(same, w)
        self.assertEqual(len(off), 1)
        self.assertIn("2025 energy unexplained_pct", off[0])
        code = src("warehouse", "derived", "demand_weather_charging.py")
        self.assertIn("nothing written", code)
        self.assertNotIn("ERW_LOCK_EXEMPT", code)
        self.assertNotIn("warehouse/output/", code.split('"""', 2)[2], "the script writes no table")
        self.assertNotIn(EM, code)


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        w, c = files()
        cls.w, cls.c = w, c
        cls.combos = [(slug, y) for slug in FIGURES for y in sorted(c["years"])]
        draws = [{"id": "default", "page": "../app/demand/page.tsx", "query": {"view": "weather"}}]
        draws += [{"id": f"{s}|{y}", "page": "../app/demand/page.tsx", "query": {"view": "weather", "figure": s, "year": y}} for s, y in cls.combos]
        cls.got = draw(draws)
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k}: {v}")

    def test_the_first_sentence_says_four_grids(self):
        s = summary(self.got["default"])
        self.assertTrue(s.startswith("In 2025, against the average of 2019 to 2021, the year's energy grew by more than the temperature explains in 4 of the 6 grids other than California that hold the figure: "), s)
        first = s.split(" California's remainder")[0]
        self.assertNotIn("CAISO", first)
        for name in ("ERCOT", "SPP", "PJM", "MISO"):
            self.assertIn(name + " (", first)
        self.assertIn("; in the other 2 the part the temperature does not explain is smaller than the fit's own error.", first)

    def test_california_has_its_own_sentence_from_the_file(self):
        s = summary(self.got["default"])
        g = self.c["years"]["2025"]["energy"]
        want = f"{CHARGING} Without it the 2025 figure is {signed(js_round(g['unexplained_pct']))} percent, give or take {one(js_round(g['uncertainty_pct']))}, which is not a finding."
        self.assertTrue(s.endswith(want), s)
        self.assertEqual(want, "California's remainder is the charging of its batteries, which EIA counts as demand. Without it the 2025 figure is -1.8 percent, give or take 2.8, which is not a finding.")
        n = marked(self.got["default"])
        self.assertEqual((n["apart|u"], n["apart|pm"], n["sum|found"]), ("-1.8", "2.8", "4"))
        self.assertNotIn("sum|CISO|u", n)

    def test_every_figure_and_year_counts_the_six_others_and_reads_california_from_the_file(self):
        for slug, y in self.combos:
            key, html = FIGURES[slug], self.got[f"{slug}|{y}"]
            s, n = summary(html), marked(html)
            g, p = self.c["years"][y][key], self.w["grids"]["CISO"]["years"][y][key]
            others = [self.w["grids"][b]["years"].get(y, {}).get(key) for b in self.w["grids"] if b != "CISO"]
            held = [o for o in others if o]
            up = [o for o in held if o["finding"] and o["unexplained_pct"] >= 0]
            self.assertIn(f"in {len(up)} of the {len(held)} grids other than California that hold the figure", s, (slug, y))
            self.assertEqual(n["sum|found"], str(len(up)), (slug, y))
            self.assertNotIn("sum|CISO|u", n, (slug, y))
            self.assertEqual((n["apart|u"], n["apart|pm"]), (signed(js_round(g["unexplained_pct"])), one(js_round(g["uncertainty_pct"]))), (slug, y))
            is_charging = p["finding"] and (not g["finding"] or (p["unexplained_pct"] >= 0) != (g["unexplained_pct"] >= 0))
            self.assertIn(CHARGING if is_charging else APART, s, (slug, y))
            self.assertNotIn(APART if is_charging else CHARGING, s, (slug, y))
            if g["finding"]:
                self.assertIn(f"which is a finding: growth by {'more' if g['unexplained_pct'] >= 0 else 'less'} than the temperature explains.", s, (slug, y))
            else:
                self.assertTrue(s.endswith("which is not a finding."), (slug, y, s[-80:]))
        # a part year says through which day it is read
        self.assertIn("Without it the 2026 figure, read through 6 December 2026, is ", summary(self.got["energy|2026"]))
        self.assertNotIn("read through", summary(self.got["summer|2026"]))

    def test_the_hover_lists_the_batteries(self):
        html = self.got["default"]
        m = re.search(r'title="([^"]*The warehouse cannot split them[^"]*)"', html)
        self.assertIsNotNone(m)
        why = htmllib.unescape(m.group(1))
        self.assertIn("the charging of grid batteries where EIA counts it as demand, as it does in California", why)
        for kept in ("More people, electric heating and vehicles, new industry", "datacenters", "rooftop solar, efficiency, a recession"):
            self.assertIn(kept, why)

    def test_the_table_keeps_eias_figure_and_its_hover_says_both(self):
        html = self.got["default"]
        n = marked(html)
        p = self.w["grids"]["CISO"]["years"]["2025"]["energy"]
        self.assertEqual(n["t|CISO|2025|u"], signed(js_round(p["unexplained_pct"])))
        m = re.search(r'title="([^"]*)" data-apart-why="2025"', html)
        self.assertIsNotNone(m)
        why = htmllib.unescape(m.group(1))
        self.assertTrue(why.startswith("a finding, on EIA's demand as printed. California's remainder is the charging of its batteries"), why)
        self.assertIn("-1.8 percent, give or take 2.8, which is not a finding.", why)

    def test_no_figure_is_typed(self):
        for path in (("site", "components", "demand", "Weather.tsx"), ("site", "lib", "demandweather.ts")):
            code = src(*path)
            self.assertNotIn("-1.8", code, path)
            self.assertNotIn("give or take 2.8", code, path)
            self.assertNotIn(EM, code, path)


class TheMethodNote(unittest.TestCase):
    def test_the_note_gives_the_years_from_the_files(self):
        w, c = files()
        note = src("docs", "methods", "demand_weather.md")
        self.assertIn("## California without the batteries' charging", note)
        self.assertIn("waits for a rebuild", note)
        for y in ("2022", "2023", "2024", "2025"):
            p, g = w["grids"]["CISO"]["years"][y]["energy"], c["years"][y]["energy"]
            row = f"| {y} | {signed(js_round(p['unexplained_pct']))} | {one(js_round(p['uncertainty_pct']))} | {'yes' if p['finding'] else 'no'} | {signed(js_round(g['unexplained_pct']))} | {one(js_round(g['uncertainty_pct']))} | {'yes' if g['finding'] else 'no'} |"
            self.assertIn(row, note)
        self.assertIn(f"{c['hours']['hours_kept']:,} of the {c['hours']['demand']:,} hours", note)
        self.assertNotIn(EM, note)


if __name__ == "__main__":
    unittest.main()
