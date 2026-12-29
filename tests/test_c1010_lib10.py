"""Chain 1010, Part 2, item LIB-10: the sentence under California's year after year chart of the energy mix.

Energy Research Warehouse (ERW). The owner's sentence: "To 10 June 2022 California's generation is EIA's reading
taken about ten minutes after each hour, so its solar stands about 40 minutes early. October 2019 to August 2020 and
2026 are CAISO's own data." Worked out again from the tables: the ten minutes, the 40 minutes and the months
reproduce; the day does not (the tables give 13 June 2022, with 15 June early once more), so the page prints the day
its file holds, and no day is typed.

- site/data/caiso_solar_clock.json is what warehouse/derived/caiso_solar_clock.py writes from EIA's solar for CISO
  and CAISO's own hourly supply; with ERW_AUDIT_TABLES set to the tables' folder the file is worked out again.
- the sentence is drawn under the year after year chart of California, outside any fold, from that file and from the
  page file's own marks of CAISO's months; a view without California does not carry it.

    python -m unittest tests.test_c1010_lib10 -v
"""

import html
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
TABLES = os.environ.get("ERW_AUDIT_TABLES", "")
EM = chr(0x2014)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def clock():
    return json.loads(src("site", "data", "caiso_solar_clock.json"))


def page_file():
    return json.loads(src("site", "data", "mix", "caiso.json"))


def long_day(d):
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    y, m, dd = d.split("-")
    return f"{int(dd)} {months[int(m) - 1]} {y}"


def choice(grids, cal="04"):
    return {"view": "duck", "grids": grids, "shown": grids, "period": None, "cal": cal, "year": None, "season": "all", "norm": "mw", "factor": "none", "src": "solar",
            "states": [], "ba": None, "state": None}


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("site/node_modules is not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=600)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(f"the draw failed: {r.stderr[-1500:]}")
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def text(page):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


def open_text(page):
    """The text a reader sees without opening anything: every closed <details> body is left out."""
    return text(re.sub(r"<details(?![^>]*\sopen)[^>]*>.*?</details>", " ", page, flags=re.S))


class TheFile(unittest.TestCase):
    def test_the_file_says_what_the_sentence_needs(self):
        f = clock()
        e = f["early"]
        self.assertEqual(f["by"], "warehouse/derived/caiso_solar_clock.py")
        self.assertEqual(e["median_minutes"], 40)
        self.assertEqual(e["reading_minutes_after_hour"], 10)
        self.assertEqual(e["last_day"], "2022-06-13")
        self.assertGreater(e["days_early"], 0.99 * e["days"])
        self.assertGreater(e["days"], 1300)
        self.assertEqual([s["day"] for s in f["early_days_after"]], ["2022-06-15"])
        self.assertLess(f["then"]["median_minutes"], f["rule"]["early_from_minutes"])
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "caiso_solar_clock.json")), 20_000)

    def test_the_page_file_marks_caisos_own_months(self):
        months = page_file()["months"]
        own = sorted(m for m, p in months.items() if p.get("side") == "caiso")
        self.assertEqual(own[0], "2019-10")
        self.assertIn("2020-08", own)
        self.assertNotIn("2020-09", own)
        self.assertTrue(all(m <= "2020-08" or m >= "2026-01" for m in own), own)
        self.assertEqual([m for m in sorted(months) if m.startswith("2026")], [m for m in own if m.startswith("2026")])

    def test_the_builder_only_reads(self):
        code = src("warehouse", "derived", "caiso_solar_clock.py")
        for banned in ("requests", "urllib", "anthropic", "import lock", "to_csv", "set_out_dir"):
            self.assertNotIn(banned, code.split('"""', 2)[2], banned)
        self.assertNotIn(EM, code)


class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got = draw([
            {"id": "cal", "component": "../components/mix/views.tsx", "name": "DuckView", "props": {"c": choice(["caiso"])}},
            {"id": "july", "component": "../components/mix/views.tsx", "name": "DuckView", "props": {"c": choice(["caiso"], "07")}},
            {"id": "both", "component": "../components/mix/views.tsx", "name": "DuckView", "props": {"c": choice(["ercot", "caiso"])}},
            {"id": "texas", "component": "../components/mix/views.tsx", "name": "DuckView", "props": {"c": choice(["ercot"])}},
        ])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k} was not drawn: {v}")
        e = clock()["early"]
        cls.said = (f"To {long_day(e['last_day'])} California's generation is EIA's reading taken about ten minutes after each hour, so its solar stands about "
                    f"40 minutes early. October 2019 to August 2020 and 2026 are CAISO's own data.")

    def test_it_is_drawn_under_the_year_after_year_chart_outside_a_fold(self):
        for k in ("cal", "july", "both"):
            self.assertIn(self.said, open_text(self.got[k]), k)
            self.assertEqual(text(self.got[k]).count("EIA's reading taken about"), 1, k)
        page = self.got["cal"]
        chart = page.index("year after year")
        at = page.index("data-mix-caiso-clock")
        nxt = page.index("Solar by hour")
        self.assertTrue(chart < at < nxt, "the sentence stands under the first year after year chart and before the next block")

    def test_the_day_is_the_files_and_the_owners_day_is_not_typed(self):
        e = clock()["early"]
        self.assertIn(f'data-mix-caiso-clock="{e["last_day"]}"', self.got["cal"])
        for path in (("site", "lib", "caisosolarclock.ts"), ("site", "components", "mix", "views.tsx")):
            code = src(*path)
            for typed in ("2022-06", "June 2022", "40 minutes", "ten minutes", "October 2019", "August 2020"):
                self.assertNotIn(typed, code, f"{path[-1]} types {typed}")
        self.assertNotIn("10 June 2022", text(self.got["cal"]))

    def test_the_hover_says_how_it_was_measured(self):
        m = re.search(r'data-mix-caiso-clock="[^"]*"[^>]*>\s*<span[^>]*title="([^"]*)"', self.got["cal"])
        self.assertIsNotNone(m)
        why = html.unescape(m.group(1))
        e = clock()["early"]
        self.assertIn(f"{e['days_early']:,} of {e['days']:,} days", why)
        self.assertIn("15 June 2022 stands early too", why)
        self.assertIn("Measured on solar", why)

    def test_a_view_without_california_does_not_carry_it(self):
        self.assertNotIn("EIA's reading taken", text(self.got["texas"]))
        self.assertNotIn("data-mix-caiso-clock", self.got["texas"])

    def test_no_em_dash(self):
        for k, v in self.got.items():
            self.assertNotIn(EM, v, k)


class TheMethodNote(unittest.TestCase):
    def test_the_note_says_it_with_the_measure(self):
        note = " ".join(src("docs", "methods", "generation_mix_hourly.md").split())
        e = clock()["early"]
        self.assertIn("(chain 1010, 29 December 2026)", note)
        self.assertIn(f"To {long_day(e['last_day'])} California's generation is EIA's reading taken about ten minutes after each hour", note)
        self.assertIn(f"{e['days_early']:,} of {e['days']:,} days", note)
        self.assertIn("10 June 2022 is not reproduced", note)


@unittest.skipUnless(TABLES and all(os.path.exists(os.path.join(TABLES, n + ".csv")) for n in ("eia930_ba_wind_solar_hourly", "caiso_fuel_supply_history")),
                     "the ERW's tables are not held here (set ERW_AUDIT_TABLES to their folder)")
class TheFileFromTheTables(unittest.TestCase):
    def test_the_file_is_what_the_tables_give(self):
        import caiso_solar_clock as mod
        got = json.loads(json.dumps(mod.work(TABLES)))
        held = clock()
        for k in ("early", "early_days_after", "other_days_within", "then"):
            self.assertEqual(got[k], held[k], k)


if __name__ == "__main__":
    unittest.main()
