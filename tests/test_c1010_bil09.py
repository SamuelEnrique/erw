"""Chain 1010, item BIL-09 (session 49101): Edison's links are sce.com pages a visitor can open.

Energy Research Warehouse (ERW). /learn/bill linked Southern California Edison's Schedule TOU-D and its Preliminary
Statement Part H at files on SCE's document host, which a visitor's browser may not open (it answered 403 to the ERW's
reader on 29 December 2026). Both links now go to pages of SCE's tariff book on www.sce.com, read on that day (HTTP
200), and the link's words say where on the page the sheet is. No price was typed: the sheet did not open, so SCE's
rates stay as read on 1 October 2026 and the default bill is unchanged.

    python -m unittest tests.test_c1010_bil09 -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


TEXT = src("site", "data", "bill_rules.json")
RULES = json.loads(TEXT)


class TheLinks(unittest.TestCase):
    def test_no_link_on_sharepoint(self):
        self.assertNotIn("sharepoint.com", TEXT)
        for name in ("BillCalc.tsx", "page.tsx", "Decisions.tsx"):
            self.assertNotIn("sharepoint", src("site", "app", "learn", "bill", name), name)

    def test_edisons_two_sources_are_pages_of_sce_com(self):
        for sid, page, where in (("sce_tou_d", "https://www.sce.com/regulatory/regulatory-information/tariff-books/rates-pricing-choices", "Residential Rates"),
                                 ("sce_prelim_h", "https://www.sce.com/regulatory/regulatory-information/tariff-books", "Preliminary Statements")):
            s = RULES["sources"][sid]
            self.assertEqual(s["url"], page, sid)
            self.assertIn(where, s["where"], sid)                    # what to open on that page
            self.assertTrue(s["opened"].startswith("2026-12-29"), sid)
        self.assertIn("Sheet No. 91197-E", RULES["sources"]["sce_tou_d"]["title"])   # the sheet's own name is kept
        self.assertIn("Part H", RULES["sources"]["sce_prelim_h"]["title"])

    def test_every_source_link_is_https_and_none_is_a_document_host_of_edisons(self):
        for sid, s in RULES["sources"].items():
            self.assertTrue(s["url"].startswith("https://"), sid)
            self.assertIsNone(re.search(r"edisonintl", s["url"]), sid)

    def test_no_price_was_typed(self):
        figs = json.loads(src("replication", "bill", "page_figures.json"))
        f = {x["key"]: x for x in next(c for c in figs["cases"] if c["id"] == "sce_default")["figures"]}
        self.assertEqual(f["total"]["shown"], "$224.76")              # SCE's default bill, as before this item
        self.assertIn("Rates as effective June 1, 2026 (Sheet No. 91197-E)", RULES["bills"]["SCE"]["note"])


@unittest.skipUnless(NODE, "node is not installed")
@unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
class ThePage(unittest.TestCase):
    def test_the_card_draws_the_link_and_where(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-bill-render.mjs"], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout[-2500:] + r.stderr[-800:])
        self.assertIn("SCE: every source link is a page of sce.com, with where the sheet is on it", r.stdout)


class TheNote(unittest.TestCase):
    def test_the_note_says_what_was_read(self):
        note = src("docs", "methods", "bill.md")
        for words in ("Edison's links (chain 1010, 29 December 2026)", "rates-pricing-choices", "did not open", "No price was typed"):
            self.assertIn(words, note, words)


if __name__ == "__main__":
    unittest.main()
