"""Chain 1010, item SIT-05 (lane "sit", session 49101): /queues says how ERCOT's solar and battery plants are counted.

Energy Research Warehouse (ERW). /queues said a hybrid's second part has its own MW "in CAISO and for some of the
West's requests, and in no other grid, where a solar-with-storage request carries one figure", and that ERCOT's
solar-with-storage MW "count one figure". In Berkeley Lab's file each half of an ERCOT solar and battery plant is a
row of its own with its own MW (the second type names the other half and carries no MW), so both parts are counted
there, as two requests. Berkeley Lab's own summary joins the halves and counts 1,527 active requests in ERCOT, where
the file's rows, which the page counts, are 1,796.

  1. the page draws the list's sentence, with 1,527 as a link to Berkeley Lab's data file, wherever it spoke of a
     hybrid's parts, and beside it the count of the file's rows, computed from the page's file;
  2. "in no other grid" is gone from the page;
  3. 1,527 is the publisher's: sheet "02. Data Sample by Region" of the kept copy of its data file, where that copy is
     on the machine; and the file's rows bear the sentence out, where the table is on the machine.

    python -m unittest tests.test_c1010_sit05 -v
"""

import csv
import glob
import json
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
TABLE = os.path.join(TABLES, "lbnl_interconnection_queue.csv")
BOOKS = sorted(glob.glob(os.path.join(os.path.dirname(os.path.normpath(TABLES)), "raw", "lbnl_queues", "*", "*.xlsx")))
URL = "https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx"
SENTENCE = ("In ERCOT each half of a solar and battery plant is a request of its own with its own MW. "
            "Berkeley Lab, which joins the halves, counts 1,527.")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def draw(grid, tech):
    d = tempfile.mkdtemp(prefix="c1010_sit05_")
    try:
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/battery-awards-page-register.mjs", "scripts/queues-page.mjs", grid, tech,
                              os.path.join(d, "p.txt"), os.path.join(d, "p.html")], capture_output=True, text=True, encoding="utf-8", timeout=600, cwd=SITE)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        with open(os.path.join(d, "p.txt"), encoding="utf-8") as f:
            text = f.read()
        with open(os.path.join(d, "p.html"), encoding="utf-8") as f:
            return text, f.read()
    finally:
        shutil.rmtree(d, ignore_errors=True)


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.file = json.loads(src("site", "data", "queues.json"))
        cls.pages = {k: draw(*k) for k in (("ercot", "all"), ("us", "all"), ("pjm", "solar_battery"))}

    def test_the_sentence_is_drawn_with_1_527(self):
        rows = self.file["views"]["ercot|all"]["whole"]["total_active_requests"]
        import html as _html
        import re
        for k, (_, html) in self.pages.items():
            flat = " ".join(_html.unescape(re.sub(r"<[^>]+>", "", html)).split())   # the words as read, a link's words in their place
            self.assertIn(SENTENCE, flat, k)
            self.assertIn(f"the file's rows, which this page counts, are {rows:,}", flat, k)
            self.assertIn(f'href="{URL}"', html, k)
            self.assertIn('data-ercot-halves="1527"', html, k)

    def test_in_no_other_grid_is_gone(self):
        for k, (text, _) in self.pages.items():
            self.assertNotIn("in no other grid", text, k)
        page = src("site", "app", "queues", "page.tsx")
        self.assertNotIn("in no other grid", page)
        self.assertNotIn("where ERCOT&apos;s, PJM&apos;s and the rest count one figure", page)

    def test_what_the_page_had_is_kept(self):
        text = " ".join(self.pages[("us", "all")][0].split())
        self.assertIn("a hybrid's second part has its own MW in CAISO and for some of the West's requests", text)
        self.assertIn("the grids' MW of hybrids are not alike", text)
        self.assertIn("active requests have a battery part that carries no MW in the file", text)

    def test_the_method_note(self):
        note = src("docs", "methods", "interconnection_queue_summary.md")
        self.assertIn("each half of a solar and battery plant is a request of its own with its own MW", note)
        self.assertIn("1,527", note)
        self.assertIn(URL, note)


@unittest.skipUnless(BOOKS, "the kept copy of Berkeley Lab's data file is not on this machine")
class ThePublishersCount(unittest.TestCase):
    def test_sheet_02_gives_ercot_1_527_active_requests(self):
        import openpyxl
        wb = openpyxl.load_workbook(BOOKS[-1], read_only=True, data_only=True)
        ws = [w for w in wb.worksheets if w.title.startswith("02.")][0]
        self.assertEqual(ws.title, "02. Data Sample by Region")
        rows = {r[0]: r for r in ws.iter_rows(min_row=3, max_row=14, values_only=True) if r and r[0]}
        self.assertEqual(rows["Region"][1], "n")
        self.assertEqual(rows["ERCOT"][1], 1527)


@unittest.skipUnless(os.path.isfile(TABLE), "lbnl_interconnection_queue is not on this machine")
class TheFilesRows(unittest.TestCase):
    def test_each_half_is_a_row_with_its_own_mw(self):
        with open(TABLE, encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(line for line in f if not line.startswith("#")) if r["region"] == "ERCOT" and r["status"] == "active"]
        file = json.loads(src("site", "data", "queues.json"))
        self.assertEqual(len(rows), file["views"]["ercot|all"]["whole"]["total_active_requests"])
        halves = [r for r in rows if r["type_2"].strip()]
        self.assertTrue(halves)
        self.assertTrue(all(not r["mw_2"].strip() and float(r["mw_1"]) > 0 for r in halves), "a half names the other and carries its own MW only")
        first = {t: sum(1 for r in halves if r["type_1"] == t) for t in ("Solar", "Battery")}
        self.assertGreater(first["Solar"], 200)
        self.assertGreater(first["Battery"], 200)   # the battery halves: rows of their own, found in no other grid's hybrids
        # the publisher's joined count is the rows less one of each pair, to a row
        self.assertLessEqual(abs((len(rows) - 1527) - len(halves) / 2), 1)


if __name__ == "__main__":
    unittest.main()
