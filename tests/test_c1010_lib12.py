"""Chain 1010, Part 2, item LIB-12: /data has a short list headed Corrections: the day, the table, what was wrong,
the old figure and the new.

Energy Research Warehouse (ERW). Two corrections, each worked out again by warehouse/derived/corrections.py from
files on the machine (it asks nothing of any server and writes one small file of the site, site/data/corrections.json):

  - 24 December 2026, spp_curtailment_daily: a fuel's total counted SPP's "curtailed for energy" twice. SPP's wind and
    solar curtailment in 2024 was 15.65 TWh and is 13.06. The list this item came from says 2025; the two figures are
    2024's (2025 is 13.50 and 11.60), so the page says 2024.
  - 22 December 2026, the carbon intensity tables: from 12 December 2023 to 15 December 2025 EIA's natural gas for
    California also held geothermal, biomass and battery charging. California's CO2 per MWh generated in May 2025 was
    138.1 kg and is 79.6.

The page draws the list from the file, outside any fold; no figure is typed in the page. With ERW_AUDIT_TABLES naming
the tables' folder (and EIA's saved extract for California beside it, under warehouse/raw) the figures are worked
out again here.

    python -m unittest tests.test_c1010_lib12 -v
"""

import glob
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
EXTRACTS = sorted(glob.glob(os.path.join(TABLES, "..", "raw", "eia930_emissions", "*", "CISO_hours.csv"))) if TABLES else []
EM = chr(0x2014)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def held():
    return json.loads(src("site", "data", "corrections.json"))


def fig(v, decimals):
    return f"{v:,.{decimals}f}"


def text(page):
    page = re.sub(r"</?(?:span|a|strong|em|b|i|code|abbr)(?:\s[^>]*)?>", "", page)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


def open_text(page):
    return text(re.sub(r"<details(?![^>]*\sopen)[^>]*>.*?</details>", " ", page, flags=re.S))


class TheFile(unittest.TestCase):
    def test_spps_curtailment(self):
        r = {x["id"]: x for x in held()["rows"]}["spp_curtailment_total"]
        self.assertEqual((r["day"], r["day_words"], r["tables"]), ("2026-12-24", "24 December 2026", ["spp_curtailment_daily"]))
        self.assertEqual((fig(r["old"], r["decimals"]), fig(r["new"], r["decimals"]), r["unit"]), ("15.65", "13.06", "TWh"))
        self.assertIn("2024", r["of"])
        self.assertIn("twice", r["wrong"])

    def test_californias_co2_rate_with_its_period(self):
        r = {x["id"]: x for x in held()["rows"]}["california_co2_rate"]
        self.assertEqual((r["day"], r["day_words"]), ("2026-12-22", "22 December 2026"))
        self.assertIn("carbon_intensity_monthly", r["tables"])
        self.assertEqual((fig(r["old"], r["decimals"]), fig(r["new"], r["decimals"]), r["unit"]), ("138.1", "79.6", "kg per MWh"))
        self.assertIn("May 2025", r["of"])
        self.assertIn("12 December 2023 to 15 December 2025", r["wrong"])

    def test_every_row_has_the_five_things_and_a_note(self):
        f = held()
        self.assertEqual(f["by"], "warehouse/derived/corrections.py")
        self.assertEqual([r["day"] for r in f["rows"]], sorted((r["day"] for r in f["rows"]), reverse=True))
        for r in f["rows"]:
            for k in ("day", "day_words", "tables", "wrong", "of", "old", "new", "unit", "note"):
                self.assertTrue(r[k] or r[k] == 0, (r["id"], k))
            self.assertNotEqual(fig(r["old"], r["decimals"]), fig(r["new"], r["decimals"]))
            self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "methods", r["note"] + ".md")), r["note"])
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "corrections.json")), 6_000)

    def test_the_builder_only_reads(self):
        code = src("warehouse", "derived", "corrections.py")
        for banned in ("requests", "urllib", "anthropic", "import lock", "to_csv", "set_out_dir"):
            self.assertNotIn(banned, code.split('"""', 2)[2], banned)
        self.assertNotIn(EM, code)

    @unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "spp_curtailment_daily.csv")) and EXTRACTS, "ERW_AUDIT_TABLES does not name the tables' folder, or EIA's extract is not beside it")
    def test_the_figures_worked_out_again(self):
        import corrections as c
        got = {r["id"]: r for r in c.build(TABLES, EXTRACTS[-1])["rows"]}
        for r in held()["rows"]:
            g = got[r["id"]]
            self.assertEqual((fig(g["old"], g["decimals"]), fig(g["new"], g["decimals"])), (fig(r["old"], r["decimals"]), fig(r["new"], r["decimals"])), r["id"])


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("site/node_modules is not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as f:
                json.dump({"draws": [{"id": "data", "page": "../app/data/page.tsx", "query": {}}]}, f)
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                                   cwd=SITE, capture_output=True, text=True, timeout=600)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError(f"the draw failed: {r.stderr[-1500:]}")
            with open(out, encoding="utf-8") as f:
                cls.page = json.load(f)["data"]
        if not isinstance(cls.page, str):
            raise AssertionError(f"/data was not drawn: {cls.page}")

    def section(self):
        m = re.search(r'<section id="corrections".*?</section>', self.page, flags=re.S)
        self.assertIsNotNone(m, "no section with the id corrections")
        return m.group(0)

    def test_a_list_headed_corrections_outside_any_fold(self):
        s = self.section()
        self.assertRegex(s, r"<h2[^>]*>Corrections</h2>")
        self.assertNotIn("<details", s)
        before = self.page[:self.page.index('<section id="corrections"')]
        self.assertEqual(len(re.findall(r"<details", before)), len(re.findall(r"</details>", before)), "the section stands inside a fold")
        self.assertIn('<a href="#corrections">Corrections</a>', self.page)

    def test_spps_row_is_drawn(self):
        t = open_text(self.section())
        for said in ("24 December 2026", "spp_curtailment_daily", "counted SPP's \"curtailed for energy\" twice", "2024", "15.65 TWh", "13.06 TWh"):
            self.assertIn(said, t, said)

    def test_californias_row_is_drawn_with_its_period(self):
        t = open_text(self.section())
        for said in ("22 December 2026", "carbon_intensity_monthly", "12 December 2023 to 15 December 2025", "May 2025", "138.1 kg per MWh", "79.6 kg per MWh"):
            self.assertIn(said, t, said)

    def test_each_row_is_what_the_file_holds_and_names_its_note(self):
        s = self.section()
        t = open_text(s)
        for r in held()["rows"]:
            self.assertIn(f"{fig(r['old'], r['decimals'])} {r['unit']}", t)
            self.assertIn(f"{fig(r['new'], r['decimals'])} {r['unit']}", t)
            self.assertIn(r["wrong"], t)
            self.assertIn(f'data-correction-note="{r["note"]}"', s)   # the link to its method note (drawn as text while that page is in review)

    def test_no_figure_is_typed_in_the_page(self):
        code = src("site", "app", "data", "page.tsx")
        for typed in ("15.65", "13.06", "138.1", "79.6", "curtailed for energy"):
            self.assertNotIn(typed, code, typed)


if __name__ == "__main__":
    unittest.main()
