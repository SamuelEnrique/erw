"""Chain 1010, item FOR-07: a flagged month of the operator's filing is not said to be "not the operator's own forecast".

Energy Research Warehouse (ERW). Where the forecast an operator files on Form EIA-930 is more than 5 percent from the
demand it forecasts over a whole month, /forecast said "In those months the filed forecast is not the operator's own
forecast." The check cannot show that. Texas has one such month, February 2021, and there the filing was ERCOT's own
forecast: demand fell short of it because ERCOT cut load. The page now says "In those months the two do not measure the
same demand, or demand was cut." and, for Texas, "In February 2021 ERCOT cut up to 20,000 MW of load.", the figure
ERCOT's own (its board deck of 24 February 2021, linked).

    python -m unittest tests.test_c1010_for07 -v
"""

import glob
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
OLD = "is not the operator's own forecast"
NEW = "In those months the two do not measure the same demand, or demand was cut."
TEXAS = "In February 2021 ERCOT cut up to 20,000 MW of load."
DECK = "https://www.ercot.com/files/docs/2021/02/24/2.2_REVISED_ERCOT_Presentation.pdf"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def flagged_months(place):
    d = json.loads(src("site", "data", "predict", f"{place}.json"))
    of = ((d.get("series") or {}).get("demand") or {}).get("operator_filing") or {}
    cols = of.get("months_columns") or []
    if "flagged" not in cols:
        return []
    return [m[cols.index("month")] for m in of.get("months") or [] if m[cols.index("flagged")] is True]


def another_flagged_place():
    """A place other than Texas whose filing has a flagged month and no February 2021 among them."""
    for f in sorted(glob.glob(os.path.join(SITE, "data", "predict", "ba-*.json"))):
        place = os.path.basename(f)[:-5]
        months = flagged_months(place)
        if place != "ba-erco" and months and "2021-02" not in months:
            return place
    raise AssertionError("no other place has a flagged month")


def draw(queries):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"queries": queries, "keep": "html"}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-forecast-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return {g["query"]["a"]: g["html"] for g in json.load(f)}


def words(html):
    t = re.sub(r"<[^>]+>", " ", html).replace("&#x27;", "'").replace("&amp;", "&").replace("&quot;", '"')
    return re.sub(r"\s+", " ", t)


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.other = another_flagged_place()
        cls.html = draw([{"a": "region-tex", "s": "demand"}, {"a": "ba-erco", "s": "demand"}, {"a": cls.other, "s": "demand"}])

    def says(self, place):
        html = self.html[place]
        at = html.index('data-fc-filing-says="a"')
        return html[at:html.index("</p>", at)]

    def test_texas_lacks_the_old_words_and_names_the_load_cut(self):
        for place in ("region-tex", "ba-erco"):
            self.assertEqual(flagged_months(place), ["2021-02"], place)
            self.assertNotIn(OLD, words(self.html[place]), place)
            p = self.says(place)
            self.assertIn(NEW, words(p), place)
            self.assertIn(TEXAS, words(p), place)
            self.assertIn(f'href="{DECK}"', p, place)
            self.assertNotIn(EM, self.html[place])

    def test_another_place_has_the_new_words_and_no_texas_line(self):
        self.assertNotIn(OLD, words(self.html[self.other]))
        p = self.says(self.other)
        self.assertIn(NEW, words(p))
        self.assertNotIn("ERCOT cut", words(self.html[self.other]))


class TheWordsElsewhere(unittest.TestCase):
    def test_the_code_and_the_contract(self):
        lines = src("site", "app", "forecast", "lines.tsx")
        self.assertNotIn("is not the operator&apos;s own forecast", lines)
        self.assertNotIn(OLD, lines)
        self.assertIn(NEW, lines)
        self.assertEqual(lines.count("20,000 MW"), 1, "the publisher's figure is typed once, beside its link")
        self.assertIn(DECK, lines)

    def test_the_documents_say_the_same(self):
        contract = src("docs", "state", "page_files_predict.md")
        self.assertNotIn("is not the operator's own forecast in those months, and give", contract)
        self.assertIn("the two do not measure the same demand, or demand was cut", contract)
        note = src("docs", "methods", "predict.md")
        self.assertNotIn("In several places it is not the operator's own forecast.", note)
        self.assertNotIn(EM, note)
        self.assertNotIn(EM, contract)


if __name__ == "__main__":
    unittest.main()
