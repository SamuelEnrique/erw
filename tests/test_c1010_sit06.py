"""Chain 1010, item SIT-06 (lane "sit", session 49101): /queues says why its total is below Berkeley Lab's own.

Energy Research Warehouse (ERW). /queues set Berkeley Lab's "about 749 GW" of storage beside the 552.7 GW of the data
file's parts and said "the two are not reconciled", with "a likely part of the difference, not an established one".
The data file itself says how: Berkeley Lab estimates the storage of a hybrid where the queue gives it no MW, and
leaves those estimates out of the request rows. The page now says, for the United States, under the active capacity
and under the storage figures: "Berkeley Lab estimates the battery of a hybrid where the queue gives it no MW. ERW
adds no estimate. That is the whole difference, 196 GW: its own total is 2,061 GW."

  1. 2,061 is the publisher's (the sheet "07. Active Capacity by Year" of its data file, typed with its link) and 196
     is computed by the page: that total less the page's own active capacity;
  2. the difference of the totals is the difference of the storage figures (sheet "14. Hybrid Capacity" against the
     file's parts), within half a GW: nothing else is in it;
  3. the typed figures are the kept workbook's, where that copy is on the machine.

    python -m unittest tests.test_c1010_sit06 -v
"""

import glob
import html as _html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
BOOKS = sorted(glob.glob(os.path.join(os.path.dirname(os.path.normpath(TABLES)), "raw", "lbnl_queues", "*", "*.xlsx")))
URL = "https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def typed():
    """The publisher's figures as the page types them (OWN_SUMMARY), read from the page's source."""
    s = src("site", "app", "queues", "page.tsx")
    m = re.search(r"active_gw: \{ earlier: ([\d.]+), entered: ([\d.]+), sheet: \"([^\"]+)\" \}", s)
    g = re.search(r"storage_gw: \{ hybrid: ([\d.]+), standalone: ([\d.]+), sheet: \"([^\"]+)\" \}", s)
    if not m or not g:
        raise AssertionError("OWN_SUMMARY holds no active_gw or storage_gw")
    return {"earlier": float(m.group(1)), "entered": float(m.group(2)), "sheet7": m.group(3), "hybrid": float(g.group(1)), "standalone": float(g.group(2)), "sheet14": g.group(3)}


def draw(grid, tech):
    d = tempfile.mkdtemp(prefix="c1010_sit06_")
    try:
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/battery-awards-page-register.mjs", "scripts/queues-page.mjs", grid, tech,
                              os.path.join(d, "p.txt"), os.path.join(d, "p.html")], capture_output=True, text=True, encoding="utf-8", timeout=600, cwd=SITE)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        with open(os.path.join(d, "p.html"), encoding="utf-8") as f:
            h = f.read()
        return h, " ".join(_html.unescape(re.sub(r"<[^>]+>", "", h)).split())
    finally:
        shutil.rmtree(d, ignore_errors=True)


class TheFigures(unittest.TestCase):
    def test_the_difference_of_the_totals_is_the_storage_estimate(self):
        t = typed()
        w = json.loads(src("site", "data", "queues.json"))["views"]["us|all"]["whole"]
        own, erw = t["earlier"] + t["entered"], w["total_active_mw"] / 1000
        storage_own, storage_erw = t["hybrid"] + t["standalone"], (w["active_mw_parts_battery"] + w["active_mw_parts_other_storage"]) / 1000
        self.assertEqual(f"{own:,.0f}", "2,061")
        self.assertEqual(f"{own - erw:,.0f}", "196")
        self.assertEqual(f"{storage_own:.0f}", "749")   # the "about 749 GW" of the publisher's summary page
        self.assertLess(abs((own - erw) - (storage_own - storage_erw)), 0.5, "the whole difference is storage")


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.us, cls.us_text = draw("us", "all")
        cls.ercot, cls.ercot_text = draw("ercot", "all")

    def test_the_sentence_under_the_total_and_under_the_storage_figures(self):
        words = ("Berkeley Lab estimates the battery of a hybrid where the queue gives it no MW. ERW adds no estimate. "
                 "That is the whole difference, 196 GW: its own total is 2,061 GW.")
        self.assertEqual(self.us_text.count(words), 2)
        self.assertEqual(len(re.findall(r'data-own-total="2061\.\d+"', self.us)), 2)
        self.assertIn(f'href="{URL}"', self.us)

    def test_only_the_united_states_has_it(self):
        self.assertNotIn("its own total is", self.ercot_text)

    def test_not_reconciled_is_gone_and_the_rest_is_kept(self):
        self.assertNotIn("the two are not reconciled", self.us_text)
        self.assertNotIn("not an established one", self.us_text)
        for kept in ("Storage in the queue, every part: about 749 GW", "552.7 GW in the data file's active parts",
                     "1,507 active requests have a battery part that carries no MW in the file", "326.2 GW of capacity in all"):
            self.assertIn(kept, self.us_text, kept)

    def test_the_method_note(self):
        note = src("docs", "methods", "interconnection_queue_summary.md")
        self.assertIn("Berkeley Lab estimates the battery of a hybrid where the queue gives it no MW", note)
        self.assertIn("2,061.3 GW", note)
        self.assertIn(URL, note)


@unittest.skipUnless(BOOKS, "the kept copy of Berkeley Lab's data file is not on this machine")
class ThePublishersSheets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import openpyxl
        cls.wb = openpyxl.load_workbook(BOOKS[-1], read_only=True, data_only=True)

    def sheet(self, title):
        return [w for w in self.wb.worksheets if w.title == title][0]

    def test_sheet_07_gives_the_total(self):
        t = typed()
        rows = [r for r in self.sheet(t["sheet7"]).iter_rows(min_row=24, values_only=True) if r and r[0] == 2025]
        by = {r[1]: r[2] for r in rows}
        self.assertAlmostEqual(by["Entered queues in earlier year"], t["earlier"], places=3)
        self.assertAlmostEqual(by["Entered queues in year shown"], t["entered"], places=3)

    def test_sheet_14_gives_the_storage_and_says_it_is_estimated(self):
        t = typed()
        ws = self.sheet(t["sheet14"])
        by = {(r[0], r[1]): r[2] for r in ws.iter_rows(min_row=26, max_row=40, values_only=True) if r and r[0]}
        self.assertAlmostEqual(by[("Storage*", "Hybrid")], t["hybrid"], places=3)
        self.assertAlmostEqual(by[("Storage*", "Standalone")], t["standalone"], places=3)
        notes = " ".join(str(c) for r in ws.iter_rows(min_row=19, max_row=24, values_only=True) for c in r if c)
        self.assertIn("Hybrid storage capacity is estimated for some projects", notes)
        book = " ".join(str(c) for r in self.sheet("04. Data Codebook").iter_rows(values_only=True) for c in r if c)
        self.assertIn("imputed storage capacity for hybrid and co-located generators where mw_2 and mw_3 values are missing", book)
        self.assertIn("Those imputed values are excluded from the data reported here", book)


if __name__ == "__main__":
    unittest.main()
