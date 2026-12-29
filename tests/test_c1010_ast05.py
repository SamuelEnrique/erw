"""Chain 1010, Part 2, item AST-05: the owners tab of /storage ("Who owns the batteries").

Energy Research Warehouse (ERW). The owner's words: "These are the names that file with EIA, often one project company
a plant. NextEra, the largest owner by its own annual report (6,168 MW at the end of 2025), is not on this list,
because most of its batteries are filed under other names." Label: "Filed by the five largest names". Titles stay
(tests/test_session239.py).

- The first sentence and the label are drawn on every grid, outside any fold.
- The second sentence carries a publisher's figure. This session could not read NextEra's annual report (its
  investor site refused the reader's robots request, so no request for the report was made), and a publisher's
  figure is typed only from its document. So the page draws the second sentence from a file,
  site/data/storage_owner_reports.json, when that file holds the figure and the document's address, and draws nothing
  of it until then. The file holds neither today. Drawn here on a stand-in report (the list's own figure, which is
  not in any file of the site), the sentence is the owner's, word for word; and it is not drawn when the figure is no
  longer above the list's largest name, or when the company's name is on the list.

    python -m unittest tests.test_c1010_ast05 -v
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
FIRST = "These are the names that file with EIA, often one project company a plant."
# the list's own figure and a stand-in address: for the draw below only, in no file of the site
STAND_IN = {"name": "NextEra", "match": "nextera", "mw": 6168, "as_of": "the end of 2025", "source": "a stand-in for the test", "url": "https://example.org/annual-report"}
SECOND = ("NextEra, the largest owner by its own annual report (6,168 MW at the end of 2025), is not on this list, because most of its batteries are filed "
          "under other names.")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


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


def view(report=None, **sp):
    props = {"sp": sp}
    if report is not None:
        props["report"] = report
    return {"component": "../app/storage/owners/view.tsx", "name": "OwnersView", "props": props}


class TheOwnersTab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        snap = json.loads(src("site", "data", "storage_owners.json"))
        cls.largest = max(o["grids"].get("us", {}).get("operating_mw", 0) for o in snap["owners"].values())
        cls.snap = snap
        cls.got = draw([
            {"id": "us", **view()},
            {"id": "ercot", **view(grid="ercot")},
            {"id": "page", "page": "../app/storage/page.tsx", "query": {"tab": "owners"}},
            {"id": "with", **view(STAND_IN)},
            {"id": "with_caiso", **view(STAND_IN, grid="caiso")},
            {"id": "smaller", **view({**STAND_IN, "mw": cls.largest})},
            {"id": "on_the_list", **view({**STAND_IN, "name": "Engie", "match": "engie"})},
            {"id": "no_address", **view({**STAND_IN, "url": None})},
        ])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k} was not drawn: {v}")

    def test_the_first_sentence_is_drawn_outside_a_fold(self):
        for k in ("us", "ercot", "page", "with"):
            self.assertIn(FIRST, open_text(self.got[k]), k)
            self.assertEqual(text(self.got[k]).count(FIRST), 1, k)
        page = self.got["us"]
        self.assertTrue(page.index('data-summary="1"') < page.index("data-owner-names") < page.index("Filed by the five largest names"))

    def test_the_label_says_filed_by_the_five_largest_names(self):
        for k in ("us", "ercot", "page"):
            self.assertIn("Filed by the five largest names", open_text(self.got[k]), k)
            self.assertNotIn("Held by the five largest", text(self.got[k]), k)

    def test_the_titles_stay(self):
        for title in ("Who owns the batteries", "The largest owners, operating MW", "Operating: the largest owners", "Planned: the largest owners", "What an owner is here", "What is counted"):
            self.assertIn(title, text(self.got["us"]), title)

    def test_the_second_sentence_is_the_owners_when_the_file_holds_the_report(self):
        for k in ("with", "with_caiso"):
            self.assertIn(f"{FIRST} {SECOND}", open_text(self.got[k]), k)
        self.assertIn('<a href="https://example.org/annual-report">its own annual report</a>', self.got["with"])

    def test_the_second_sentence_is_not_drawn_when_it_would_be_untrue(self):
        self.assertGreater(STAND_IN["mw"], self.largest)
        for k in ("smaller", "on_the_list", "no_address"):
            self.assertNotIn("is not on this list", text(self.got[k]), k)
            self.assertIn(FIRST, open_text(self.got[k]), k)

    def test_no_figure_of_the_report_is_typed_and_the_file_holds_none_today(self):
        f = json.loads(src("site", "data", "storage_owner_reports.json"))
        r = f["nextera"]
        self.assertEqual((r["name"], r["match"], r["as_of"]), ("NextEra", "nextera", "the end of 2025"))
        self.assertIsNone(r["mw"])
        self.assertIsNone(r["url"])
        for k in ("us", "ercot", "page"):
            self.assertNotIn("NextEra", text(self.got[k]), k)
        for code in (src("site", "app", "storage", "owners", "view.tsx"), src("site", "lib", "storageowners.ts"), src("site", "data", "storage_owner_reports.json")):
            self.assertNotIn("6,168", code)
            self.assertNotIn("6168", code)
            self.assertNotIn(EM, code)

    def test_no_name_on_the_list_is_nexteras_own(self):
        names = [o["name"] for o in self.snap["owners"].values()]
        self.assertFalse([n for n in names if "nextera" in n.lower()])


if __name__ == "__main__":
    unittest.main()
