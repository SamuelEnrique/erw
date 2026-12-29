"""Chain 1010, Part 2, item PRI-16: beside "ERCOT publishes no curtailment figure", what its market monitor prints.

Energy Research Warehouse (ERW). /curtailment says of Texas "ERCOT publishes no curtailment figure", which is true of
ERCOT and leaves out that its Independent Market Monitor prints one each year. The line of Texas (FACE.ercot in
site/lib/freeenergy.ts) and the method note of the zone table (docs/methods/ercot_sced_curtailment.md) now add: "Its
market monitor does once a year: 4.7 percent of wind and about 6 percent of solar in 2025." The two figures are the
publisher's, typed with the report's link (Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity
Markets, May 2026 on its cover, pages 13, 17 and 18, read on 29 December 2026); they are no figure of the ERW and stand in no chart.

    python -m unittest tests.test_c1010_pri16 -v
"""

import html as htmllib
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
SAID = "ERCOT publishes no curtailment figure. Its market monitor does once a year: 4.7 percent of wind and about 6 percent of solar in 2025."
URL = "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))


class TheLine(unittest.TestCase):
    def test_the_line_of_texas_ends_with_it(self):
        lib = src("site", "lib", "freeenergy.ts")
        m = re.search(r'ercot: \{ whose: "estimate", line: "([^"]*)"', lib)
        self.assertIsNotNone(m)
        self.assertTrue(m.group(1).endswith(SAID), m.group(1))
        self.assertTrue(m.group(1).startswith("The ERW's estimate: output below the limit the plants reported they could sustain."), "what the line said stays")
        self.assertIn(URL, lib, "the publisher's figures carry the report's link")
        self.assertNotIn(EM, lib)

    def test_the_method_note_says_it_with_the_link_and_the_pages(self):
        note = src("docs", "methods", "ercot_sced_curtailment.md")
        self.assertIn(SAID, note)
        line = next(x for x in note.split("\n") if SAID in x)
        self.assertIn(URL, line)
        self.assertIn("pages 13, 17 and 18", line)
        self.assertIn("May 2026", line, "the month on the report's cover")
        self.assertIn("May 2026, pages 13, 17 and 18", src("site", "lib", "freeenergy.ts"))
        self.assertNotIn(EM, note)


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        draws = [{"id": "texas", "page": "../app/curtailment/page.tsx", "query": {"grid": "ercot"}}, {"id": "california", "page": "../app/curtailment/page.tsx", "query": {}}]
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as f:
                json.dump({"draws": draws}, f)
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                                   cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise unittest.SkipTest(f"node did not answer: {exc}")
            if r.returncode != 0:
                raise AssertionError((r.stdout + r.stderr)[-1500:])
            with open(out, encoding="utf-8") as f:
                cls.drawn = json.load(f)
        for k, v in cls.drawn.items():
            if isinstance(v, dict):
                raise AssertionError(f"{k}: {v['error']}")

    def test_texas_says_it_under_the_summary_with_the_link_outside_any_fold(self):
        html = self.drawn["texas"]
        m = re.search(r'<p[^>]*data-face="ercot"[^>]*>(.*?)</p>', html, re.S)
        self.assertIsNotNone(m, "the line of Texas is not drawn")
        self.assertIn(SAID, text(m.group(1)))
        self.assertIn(f'href="{URL}"', m.group(1))
        self.assertIn("Potomac Economics, 2025 State of the Market Report", text(m.group(1)))
        opened = []
        for d in re.finditer(r"<details\b([^>]*)>|</details>", html[:m.start()]):
            if d.group(0).startswith("</"):
                opened.pop()
            else:
                opened.append(" open" in d.group(1))
        self.assertTrue(all(opened), "the line stands in a closed fold")

    def test_the_table_of_whose_number_holds_the_same_line_and_california_no_link(self):
        html = self.drawn["california"]
        m = re.search(r'data-whose="ercot">([^<]*)<', html)
        self.assertIsNotNone(m)
        self.assertTrue(htmllib.unescape(m.group(1)).endswith(SAID))
        face = re.search(r'<p[^>]*data-face="caiso"[^>]*>(.*?)</p>', html, re.S).group(1)
        self.assertNotIn("potomaceconomics", face)


if __name__ == "__main__":
    unittest.main()
