"""Chain 1010, Part 2, item AST-10: the sentence under the fuel table of /supply ("Fuel burned for power").

Energy Research Warehouse (ERW). The owner's sentence: "Coal is turned into tons at one heat content for every grid,
19.0 MMBtu a ton. Texas's coal is nearer 15.6 and PJM's nearer 21.9, so Texas's tons read about a fifth low and PJM's
about a sixth high." Worked out again: 19.0 is the page file's own stated heat content; 15.6 and 21.9 are the MMBtu
over the short tons that the power plants of ERCOT's and PJM's balancing authorities burned for electricity in 2025
(EIA, Form EIA-923, page 1, the final workbook of 2025), 15.589 and 21.868. The two round fractions are the same
figures in round words (18 percent low, 15 percent high), and the page prints the percents it computes, so that no
figure of the sentence is typed.

- site/data/supply_coal_heat.json is what warehouse/derived/coal_heat_content.py writes from EIA's saved workbook.
- the sentence is drawn under the table of the burn group, above the box of two grids side by side, outside any fold,
  from that file and from site/data/supply.json; a view without the burn group does not carry it.

    python -m unittest tests.test_c1010_ast10 -v
"""

import html
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def heat():
    return json.loads(src("site", "data", "supply_coal_heat.json"))


def stated():
    c = json.loads(src("site", "data", "supply.json"))["heat_content"]["coal"]
    assert c["unit"] == "thousand short tons/d", c
    return c["mmbtu_per_unit"] / 1000


def said():
    h, s = heat()["grids"], stated()
    tx, pjm = h["ercot"]["mmbtu_per_short_ton"], h["pjm"]["mmbtu_per_short_ton"]
    return (f"Coal is turned into tons at one heat content for every grid, {s:.1f} MMBtu a ton. Texas's coal is nearer {tx:.1f} and PJM's nearer "
            f"{pjm:.1f}, so Texas's tons read about {round((1 - tx / s) * 100)} percent low and PJM's about {round((pjm / s - 1) * 100)} percent high.")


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
        f = heat()
        self.assertEqual(f["by"], "warehouse/derived/coal_heat_content.py")
        self.assertEqual(f["year"], 2025)
        self.assertIn("EIA-923", f["source"])
        self.assertTrue(f["source_url"].startswith("https://www.eia.gov/"))
        self.assertTrue(f["workbook"].endswith("_2025_Final.xlsx"), f["workbook"])
        self.assertEqual(sorted(f["grids"]), ["ercot", "pjm"])
        self.assertEqual({g: v["balancing_authority"] for g, v in f["grids"].items()}, {"ercot": "ERCO", "pjm": "PJM"})
        for g, v in f["grids"].items():
            self.assertEqual(v["mmbtu_per_short_ton"], round(v["mmbtu"] / v["short_tons"], 3), g)
            self.assertEqual(sum(v["short_tons_by_fuel"].values()), v["short_tons"], g)
            self.assertTrue(set(v["short_tons_by_fuel"]) <= set(f["fuels"]), g)
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "supply_coal_heat.json")), 5_000)

    def test_the_owners_three_figures_reproduce(self):
        h = heat()["grids"]
        self.assertEqual(f"{stated():.1f}", "19.0")
        self.assertEqual(f"{h['ercot']['mmbtu_per_short_ton']:.1f}", "15.6")
        self.assertEqual(f"{h['pjm']['mmbtu_per_short_ton']:.1f}", "21.9")
        # his round fractions, "about a fifth low" and "about a sixth high", are these two percents
        self.assertIn("about 18 percent low and PJM's about 15 percent high", said())

    def test_the_builder_only_reads(self):
        code = src("warehouse", "derived", "coal_heat_content.py")
        for banned in ("requests", "urllib", "anthropic", "import lock", "to_csv", "set_out_dir", "warehouse/output/"):
            self.assertNotIn(banned, code.split('"""', 2)[2], banned)
        self.assertNotIn(EM, code)


class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got = draw([
            {"id": "whole", "page": "../app/supply/page.tsx", "query": {}},
            {"id": "burn", "page": "../app/supply/page.tsx", "query": {"g": "burn"}},
            {"id": "pair", "page": "../app/supply/page.tsx", "query": {"g": "burn", "burna": "ercot", "burnb": "pjm"}},
            {"id": "storage", "page": "../app/supply/page.tsx", "query": {"g": "gasstor"}},
        ])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k} was not drawn: {v}")

    def test_it_is_drawn_under_the_fuel_table_outside_a_fold(self):
        for k in ("whole", "burn", "pair"):
            page = self.got[k]
            self.assertIn(said(), open_text(page), k)
            self.assertEqual(text(page).count("Coal is turned into tons at one heat content"), 1, k)
            section = page.index('data-group="burn"')
            table_end = page.index("</table>", section)
            at = page.index("data-coal-heat")
            box = page.index('id="ab"')
            self.assertTrue(section < table_end < at < box, f"{k}: the sentence stands under the burn table and above the box of two grids")

    def test_a_view_without_the_fuel_table_does_not_carry_it(self):
        self.assertNotIn("data-coal-heat", self.got["storage"])
        self.assertNotIn("one heat content", text(self.got["storage"]))

    def test_it_says_whose_figures_and_which_year_with_the_link(self):
        page = self.got["burn"]
        at = page.index("data-coal-heat")
        p = page[at:page.index("</p>", at)]
        f = heat()
        self.assertIn(f'href="{f["source_url"]}"', p)
        self.assertIn("Form EIA-923", text(p))
        self.assertIn(f"in {f['year']}", text(p))

    def test_no_figure_of_the_sentence_is_typed(self):
        page_code, lib = src("site", "app", "supply", "page.tsx"), src("site", "lib", "supply.ts")
        for code in (page_code, lib):
            for typed in ("19.0 MMBtu", "15.6", "21.9", "18 percent", "15 percent", "a fifth low", "a sixth high"):
                self.assertNotIn(typed, code, typed)
        self.assertIn("supply_coal_heat.json", page_code)
        self.assertIn("coalHeatWords", lib)


class TheNoteAndThePin(unittest.TestCase):
    def test_the_method_note_says_the_same_figures(self):
        note = src("docs", "methods", "supply_and_trade.md")
        h = heat()["grids"]
        line = next((x for x in note.splitlines() if "one heat content" in x), "")
        self.assertTrue(line, "the method note has the line")
        for figure in (f"{stated():.1f} MMBtu", f"{h['ercot']['mmbtu_per_short_ton']:.3f}", f"{h['pjm']['mmbtu_per_short_ton']:.3f}", "EIA-923", "2025", "18 percent low", "15 percent high"):
            self.assertIn(figure, line, figure)
        self.assertNotIn(EM, note)

    def test_the_pin_of_the_page_cuts_the_sentence_out(self):
        # scripts/test-supply-pin.mjs holds the page to what it was outside what was added since: the sentence stands
        # inside its own mark and is cut with the rest
        self.assertIn("data-coal-heat", src("site", "scripts", "supply-added.mjs"))


if __name__ == "__main__":
    unittest.main()
