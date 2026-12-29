"""Chain 1010, Part 2, /queues (lane "sit", session 49101): the sentence of item SIT-08 under the wait.

Energy Research Warehouse (ERW). For the United States, every technology, /queues draws the median years from request
to operation of the requests that began operating in 2025 and that the file marks operational: 5.44 years, 65.3
months. Berkeley Lab's own figure for the year is lower, and the page now says why, in the wait's note:

    "Berkeley Lab's own median for 2025 is 61 months. It counts every request with an operation date, about 130 of
     which the file marks withdrawn, active or suspended."

  1. the sentence is drawn in the note of the wait's headline for the United States, in the open, and for no other
     grid or technology;
  2. the 61 is the publisher's, typed with its link (OWN_SUMMARY.wait: 60.825 months over 294, the sheet
     "37. IR to COD - all"), and it is the kept workbook's where that copy is on the machine;
  3. the 130 is counted: site/data/queues_wait.json holds 304 requests with an operation date in 2025, 133 of them not
     operational, and the same count from every status gives 60.8 months, the publisher's median; where the table is
     on the machine the file is worked out again from it;
  4. the method note says the same.

    python -m unittest tests.test_c1010_p2_queues -v
"""

import csv
import datetime as dt
import glob
import html as _html
import json
import os
import re
import shutil
import statistics
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
TABLE = os.path.join(TABLES, "lbnl_interconnection_queue.csv")
BOOKS = sorted(glob.glob(os.path.join(os.path.dirname(os.path.normpath(TABLES)), "raw", "lbnl_queues", "*", "*.xlsx")))
WANT = ("Berkeley Lab's own median for 2025 is 61 months. It counts every request with an operation date, about 130 of which the file marks "
        "withdrawn, active or suspended.")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def typed():
    m = re.search(r'wait: \{ year: (\d+), n: (\d+), median_months: ([\d.]+), sheet: "([^"]+)" \}', src("site", "app", "queues", "page.tsx"))
    if not m:
        raise AssertionError("OWN_SUMMARY holds no wait")
    return {"year": int(m.group(1)), "n": int(m.group(2)), "median": float(m.group(3)), "sheet": m.group(4)}


def draw(grid, tech):
    d = tempfile.mkdtemp(prefix="c1010_p2q_")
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


class TheCounts(unittest.TestCase):
    def setUp(self):
        self.f = json.loads(src("site", "data", "queues_wait.json"))

    def test_the_file(self):
        f, t = self.f, typed()
        self.assertEqual((f["year"], f["with_operation_date"], f["not_operational"]), (2025, 304, 133))
        self.assertEqual(f["by_status"], {"active": 33, "operating": 171, "suspended": 4, "withdrawn": 96})
        self.assertEqual(f["with_operation_date"] - f["by_status"]["operating"], f["not_operational"])
        self.assertEqual(round(f["not_operational"] / 10) * 10, 130)
        self.assertEqual(f["vintage"], json.loads(src("site", "data", "queues.json"))["vintage"])
        # counted from every status the file's rows give the publisher's median, to a tenth of a month
        self.assertAlmostEqual(f["every_status"]["median_months"], t["median"], delta=0.05)
        self.assertEqual(round(t["median"]), 61)
        self.assertLess(abs(f["every_status"]["dated_in_order"] - t["n"]), 5)
        # and the page's own headline is the operational requests' median
        on = json.loads(src("site", "data", "queues.json"))["views"]["us|all"]["on"]["2025"]
        self.assertAlmostEqual(on["on_median_years_to_operation"], f["operational"]["median_months"] * 30.4375 / 365.25, delta=0.006)
        self.assertEqual(on["on_requests_dated"], f["operational"]["dated_in_order"])

    @unittest.skipUnless(os.path.exists(TABLE), "lbnl_interconnection_queue.csv is not on this machine")
    def test_worked_out_again_from_the_table(self):
        day = lambda s: dt.date.fromisoformat(s[:10]) if re.match(r"\d{4}-\d{2}-\d{2}", s or "") else None  # noqa: E731
        with open(TABLE, encoding="utf-8", newline="") as fh:
            on = [r for r in csv.DictReader(x for x in fh if not x.startswith("#")) if r["on_date"][:4] == "2025"]
        self.assertEqual(len(on), self.f["with_operation_date"])
        self.assertEqual(sum(1 for r in on if r["status"] != "operating"), self.f["not_operational"])
        for key, sel in (("operational", [r for r in on if r["status"] == "operating"]), ("every_status", on)):
            ms = [(day(r["on_date"]) - day(r["q_date"])).days / 30.4375 for r in sel if day(r["q_date"]) and day(r["on_date"]) >= day(r["q_date"])]
            self.assertEqual(len(ms), self.f[key]["dated_in_order"], key)
            self.assertAlmostEqual(statistics.median(ms), self.f[key]["median_months"], delta=0.006, msg=key)

    def test_the_method_note(self):
        note = src("docs", "methods", "interconnection_queue_summary.md")
        self.assertIn(WANT, note)
        self.assertIn('"37. IR to COD - all" gives a median of 60.8 months over 294 requests', note)
        self.assertIn("171 operational, 96 withdrawn, 33 active and 4 suspended, so 133 are not operational", note)


@unittest.skipUnless(BOOKS, "the kept copy of Berkeley Lab's data file is not on this machine")
class ThePublishersSheet(unittest.TestCase):
    def test_sheet_37_gives_the_median(self):
        import openpyxl
        t = typed()
        wb = openpyxl.load_workbook(BOOKS[-1], read_only=True, data_only=True)
        rows = [r for r in wb[t["sheet"]].iter_rows(min_row=26, max_row=60, values_only=True) if r and str(r[0]) == str(t["year"])]
        self.assertEqual(len(rows), 1)
        self.assertEqual(int(rows[0][1]), t["n"])
        self.assertAlmostEqual(float(rows[0][4]), t["median"], places=3)


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class ThePage(unittest.TestCase):
    def test_the_sentence_under_the_wait_for_the_united_states(self):
        h, text = draw("us", "all")
        self.assertIn(WANT, text)
        at = h.index("data-own-wait=")
        self.assertIn('data-own-wait="60.825" data-not-operational="133"', h[at:at + 80])
        # in the wait's own note: after the headline's label, in the open (no fold, no details element around it)
        label = h.rindex("Request to operation, began operating in 2025", 0, at)
        self.assertNotIn("<details", h[label:at])
        self.assertNotIn("</section>", h[label:at])
        self.assertRegex(h[at:at + 2500], r'href="https://eta-publications\.lbl\.gov/[^"]+"[^>]*>61 months</a>')

    def test_no_other_view_draws_it(self):
        for grid, tech in (("ercot", "all"), ("us", "solar")):
            h, text = draw(grid, tech)
            self.assertNotIn("data-own-wait", h, f"{grid} {tech}")
            self.assertNotIn("Berkeley Lab's own median", text, f"{grid} {tech}")


if __name__ == "__main__":
    unittest.main()
