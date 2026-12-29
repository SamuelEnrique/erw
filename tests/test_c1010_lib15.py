"""Chain 1010, Part 2, item LIB-15: the sentence beside California's CO2 rate of demand.

Energy Research Warehouse (ERW). The owner's sentence: "ERW divides by EIA's demand, which in California counts the
power batteries draw to charge. EIA divides by electricity consumed and gets about 5 percent more in 2026." Worked
out again: over the hours of 2026 the ERW's table holds, EIA's own rate in its workbook for California stands 4.8
percent above the ERW's, the same CO2 over two denominators.

- site/data/caiso_demand_rate.json is what warehouse/derived/caiso_demand_rate.py writes from the ERW's table and a
  saved copy of EIA's workbook (no request); with ERW_AUDIT_TABLES set to the tables' folder the file is worked out
  again (about a minute: the workbook is streamed).
- the sentence is drawn from that file, no figure typed, and it stands beside the rate in the three places the Grid
  tool prints California's rate of demand: the ranking of the Clean view and the grid's own Clean block, outside any
  fold, and the Now view, where the rate itself is in the fold "About these figures".

    python -m unittest tests.test_c1010_lib15 -v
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


def rate():
    return json.loads(src("site", "data", "caiso_demand_rate.json"))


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


def folds(code):
    """The spans of a component's source that lie inside a fold: <Fold>, <Note> or <details>."""
    out = []
    for tag in ("Fold", "Note", "details"):
        for m in re.finditer(rf"<{tag}\b", code):
            end = code.find(f"</{tag}>", m.start())
            out.append((m.start(), end if end > 0 else len(code), tag))
    return out


class TheFile(unittest.TestCase):
    def test_the_file_says_what_the_sentence_needs(self):
        f = rate()
        self.assertEqual(f["by"], "warehouse/derived/caiso_demand_rate.py")
        self.assertEqual((f["entity"], f["year"]), ("eia930:CISO", 2026))
        self.assertGreater(f["hours"], 7000)
        self.assertEqual(round(f["eia_more_pct"]), 5)
        # the same CO2 over two denominators: the gap is the denominators'
        self.assertAlmostEqual(100 * (f["eia_kg_per_mwh"] / f["erw_kg_per_mwh"] - 1), f["eia_more_pct"], delta=0.02)
        # the ERW's own table is the workbook's CO2 over the workbook's demand: the ERW divides by EIA's demand
        self.assertLess(f["table_gap_kg_per_mwh"], 0.05)
        self.assertEqual(sum(m["hours"] for m in f["months"]), f["hours"])
        self.assertTrue(f["workbook"]["url"].startswith("https://www.eia.gov/electricity/gridmonitor/"))
        self.assertTrue(f["workbook"]["retrieved_at"])
        self.assertLess(os.path.getsize(os.path.join(SITE, "data", "caiso_demand_rate.json")), 20_000)

    def test_the_builder_only_reads_and_asks_no_one(self):
        code = src("warehouse", "derived", "caiso_demand_rate.py").split('"""', 2)[2]
        for banned in ("requests", "urllib", "urlopen", "anthropic", "import lock", "to_csv", "set_out_dir", "http.client"):
            self.assertNotIn(banned, code, banned)
        self.assertNotIn(EM, code)


class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        got = draw([{"id": "p", "component": "../components/grid/CaisoDemandRate.tsx", "name": "CaisoDemandRate", "props": {}}])
        if not isinstance(got["p"], str):
            raise AssertionError(f"not drawn: {got['p']}")
        cls.page = got["p"]

    def test_it_is_drawn_with_the_files_figure(self):
        f = rate()
        said = ("ERW divides by EIA's demand, which in California counts the power batteries draw to charge. "
                f"EIA divides by electricity consumed and gets about {round(f['eia_more_pct'])} percent more in {f['year']}.")
        self.assertIn(said, text(self.page))
        self.assertIn("about 5 percent more in 2026", text(self.page))
        self.assertNotIn("<details", self.page)
        self.assertIn(f'data-caiso-demand-rate="{f["year"]}"', self.page)

    def test_the_hover_says_over_which_hours_and_the_link_is_eias(self):
        f = rate()
        why = html.unescape(re.search(r'title="([^"]*)"', self.page).group(1))
        self.assertIn(f"{f['hours']:,} hours of {f['year']}", why)
        self.assertIn(f"{f['erw_kg_per_mwh']:.1f} kg CO2 per MWh of EIA's demand", why)
        self.assertIn(f"{f['eia_kg_per_mwh']:.1f} per MWh", why)
        self.assertIn("generation by source plus imports less exports", why)
        lo, hi = min(f["months"], key=lambda m: m["eia_more_pct"]), max(f["months"], key=lambda m: m["eia_more_pct"])
        self.assertIn(f"{lo['eia_more_pct']:.1f} percent more", why)
        self.assertIn(f"{hi['eia_more_pct']:.1f} percent more", why)
        self.assertIn('href="https://www.eia.gov/electricity/gridmonitor/about"', self.page)

    def test_no_figure_is_typed(self):
        for path in (("site", "lib", "caisodemandrate.ts"), ("site", "components", "grid", "CaisoDemandRate.tsx")):
            code = src(*path)
            for typed in ("5 percent", "2026", "4.8", "128.", "134."):
                self.assertNotIn(typed, code, f"{path[-1]} types {typed}")
            self.assertNotIn(EM, code)


class BesideTheRate(unittest.TestCase):
    def test_the_ranking_of_the_clean_view(self):
        code = src("site", "components", "grid", "Emissions.tsx")
        at = code.index("<CaisoDemandRate")
        self.assertFalse([t for a, b, t in folds(code) if a < at < b], "the sentence stands in a fold of the ranking")
        table_end = code.index("</table>", code.index("Of demand, kg CO2/MWh"))
        self.assertTrue(table_end < at < code.index("<Cite", table_end), "the sentence stands under the ranking's table")
        # only when California's row carries a rate of demand
        self.assertRegex(code[at - 200:at], r'eia930:CISO')

    def test_the_grids_own_clean_block(self):
        code = src("site", "components", "grid", "YourGrid.tsx")
        at = code.index("<CaisoDemandRate")
        self.assertFalse([t for a, b, t in folds(code) if a < at < b], "the sentence stands in a fold of the grid's block")
        rate_at = code.index("kg CO2 per MWh used here")
        self.assertTrue(0 < at - rate_at < 700, "the sentence stands beside the rate of the power used here")
        self.assertRegex(code[at - 200:at], r'eia930:CISO')

    def test_the_now_view_beside_the_rate_in_its_fold(self):
        code = src("site", "components", "grid", "NowView.tsx")
        at = code.index("<CaisoDemandRate")
        rate_at = code.index("Of the power used here, imports counted at")
        self.assertTrue(0 < at - rate_at < 900, "the sentence stands beside the rate of the power used here")
        self.assertRegex(code[at - 200:at], r'"caiso"')


class TheMethodNote(unittest.TestCase):
    def test_the_note_says_it_with_the_measure(self):
        note = " ".join(src("docs", "methods", "emissions.md").split())
        f = rate()
        self.assertIn("(chain 1010, 29 December 2026)", note)
        self.assertIn("ERW divides by EIA's demand, which in California counts the power batteries draw to charge.", note)
        self.assertIn(f"{f['hours']:,} hours", note)
        self.assertIn(f"{f['eia_more_pct']:.1f} percent", note)
        self.assertIn(f"{f['workbook_every_hour']['eia_more_pct']:.1f} percent", note)
        self.assertIn(f"{f['erw_kg_per_mwh']:.1f} kg per MWh", note)
        self.assertIn(f"`Consumed Electricity` {f['eia_kg_per_mwh']:.1f}", note)
        lo, hi = min(f["months"], key=lambda m: m["eia_more_pct"]), max(f["months"], key=lambda m: m["eia_more_pct"])
        self.assertIn(f"from {lo['eia_more_pct']:.1f} percent above", note)
        self.assertIn(f"to {hi['eia_more_pct']:.1f} percent above", note)
        # what the note had stays
        self.assertIn("EIA's intensity columns are not in the warehouse.", note)


@unittest.skipUnless(TABLES and os.path.exists(os.path.join(TABLES, "carbon_intensity_hourly.csv")), "the ERW's tables are not held here (set ERW_AUDIT_TABLES to their folder)")
class TheFileFromTheTableAndTheWorkbook(unittest.TestCase):
    def test_the_file_is_what_they_give(self):
        import caiso_demand_rate as mod
        held = rate()
        books = [p for p in __import__("glob").glob(os.path.join(os.path.dirname(os.path.abspath(TABLES)), "raw", "eia930_emissions", "*", "*_CISO.xlsx"))
                 if os.path.getsize(p) == held["workbook"]["bytes"]]
        if not books:
            self.skipTest("the saved copy of EIA's workbook the file was written from is not on this machine")
        got = json.loads(json.dumps(mod.work(TABLES, sorted(books)[-1])))
        for k in ("year", "hours", "first_hour", "last_hour", "erw_kg_per_mwh", "eia_kg_per_mwh", "eia_more_pct", "months", "workbook_every_hour"):
            self.assertEqual(got[k], held[k], k)


if __name__ == "__main__":
    unittest.main()
