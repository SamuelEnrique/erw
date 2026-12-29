"""Chain 1010, Part 2, item LIB-14 (the owner's sentence): /terms says that the ERW's own code and the tables it
computes have no license yet.

Energy Research Warehouse (ERW). The sentence, as the owner wrote it: "ERW's own code and the tables ERW computes have
no license yet. You may read and check them. To reuse them, write to us." It is true of the repository: its root
holds no license file, and the Python package's own metadata says the license is not yet chosen. The page draws the
sentence once, under "Data licensing, per source", outside the folded list of sources. The page is drawn here by its
own code: no request leaves the machine.

    python -m unittest tests.test_c1010_lib14 -v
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
SAID = "ERW's own code and the tables ERW computes have no license yet. You may read and check them. To reuse them, write to us."


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def text(page):
    page = re.sub(r"</?(?:span|a|strong|em|b|i|code|abbr)(?:\s[^>]*)?>", "", page)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


class TheRepository(unittest.TestCase):
    def test_it_holds_no_license_for_its_code(self):
        names = [n for n in os.listdir(ROOT) if re.match(r"(?i)^(licen[cs]e|copying|unlicense)", n)]
        self.assertEqual(names, [], "the root now holds a license file: the sentence on /terms is to be read again")
        self.assertIn('license = "LicenseRef-Not-Yet-Chosen"', src("package", "pyproject.toml"))


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("site/node_modules is not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as f:
                json.dump({"draws": [{"id": "terms", "page": "../app/terms/page.tsx", "query": {}}]}, f)
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                                   cwd=SITE, capture_output=True, text=True, timeout=600)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError(f"the draw failed: {r.stderr[-1500:]}")
            with open(out, encoding="utf-8") as f:
                cls.page = json.load(f)["terms"]
        if not isinstance(cls.page, str):
            raise AssertionError(f"/terms was not drawn: {cls.page}")

    def test_the_owners_sentence_is_drawn_once_outside_a_fold(self):
        shown = text(re.sub(r"<details(?![^>]*\sopen)[^>]*>.*?</details>", " ", self.page, flags=re.S))
        self.assertIn(SAID, shown)
        self.assertEqual(text(self.page).count("have no license yet"), 1)

    def test_it_stands_under_data_licensing(self):
        m = re.search(r'<section id="licensing".*?</section>', self.page, flags=re.S)
        self.assertIsNotNone(m)
        self.assertIn("data-terms-own-license", m.group(0))
        at = self.page.index("data-terms-own-license")
        self.assertEqual(text(self.page[self.page.rindex("<p", 0, at):self.page.index("</p>", at)]), SAID)

    def test_what_the_page_said_is_still_there(self):
        t = text(self.page)
        for kept in ("Every table carries a license from its sources", "Nothing on this site is investment advice.", "In summary"):
            self.assertIn(kept, t)
        self.assertIn('data-terms-summary="5"', self.page)


if __name__ == "__main__":
    unittest.main()
