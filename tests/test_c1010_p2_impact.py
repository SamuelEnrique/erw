"""Chain 1010, Part 2, /impact (lane "sit", session 49101): the sentences of items IMP-01, IMP-02, IMP-03 and IMP-05,
each drawn, and the two method notes corrected (IMP-02, IMP-10).

Energy Research Warehouse (ERW). Each sentence is read in the page's own view drawn to HTML (no build, no server).

  IMP-01  under a picked plant's name, in the left box and in the table's head: "All figures: the whole state, not the
          county."; nothing when no plant is picked.
  IMP-02  the operating jobs row's hover, for a wind plant: "In 33 states the model also counts jobs from spending a
          property tax, in 17 it counts none, so do not compare states." The two counts are made from the model's own
          defaults (site/data/forecast/jedi_wind_property_tax.json), which this test counts again; the hover names the
          group the scenario's state is in; a solar plant's hover has none of it. docs/methods/economic_impact.md no
          longer says the workbook has no default for taxes per MW as if for every state.
  IMP-03  a Texas plant's sales cell: "before Texas's exemption of generating equipment"; its total: "without property
          tax" and the same words; none once an exemption share is typed, none in a state with no such note.
  IMP-05  a Virginia datacenter's operating jobs hover: "<half of the cell's figure> if half of the jobs on site are
          contractors, as the state's auditor found." (546 for the default); none for a Texas datacenter.
  IMP-10  docs/methods/forecast.md no longer gives, as the reason for the Texas study's gap, that JEDI's Texas defaults
          buy part of the turbines in the state (the model's default for a state is 0). The page sentence of IMP-10 is
          not drawn: its figure was not reproduced.

    python -m unittest tests.test_c1010_p2_impact -v
"""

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
WHOLE = "All figures: the whole state, not the county."
BEFORE = "before Texas&#x27;s exemption of generating equipment"


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def draw(query, rows=None):
    with tempfile.TemporaryDirectory() as tmp:
        args = ["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-impact-draw.mjs", query, "a"]
        if rows is not None:
            path = os.path.join(tmp, "rows.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump(rows, f)
            args.append(path)
        out = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=SITE)
    if out.returncode != 0:
        raise AssertionError(out.stderr[-3000:])
    return json.loads(out.stdout.strip().splitlines()[-1])["html"]


def words(s):
    s = re.sub(r"<[^>]+>", " ", s)
    for a, b in (("&#x27;", "'"), ("&quot;", '"'), ("&amp;", "&")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def cell(html, key, view="a"):
    at = html.index(f'data-cell="{view}|{key}"')
    return html[at:html.index("</td>", at)]


def tip(html, tid):
    """a hover's words: the tooltip of the Tip with this id"""
    m = re.search(r'<span role="tooltip" id="tip-' + re.escape(tid) + r'"[^>]*>(.*?)</span></span>', html, re.S)
    if not m:
        raise AssertionError(f"no hover {tid}")
    return words(m.group(1))


def jobs_text(v):
    return f"{v:,.1f}".rstrip("0").rstrip(".") if v < 100 else f"{v:,.0f}"


# rows made up for this test: no plant's own figures
ROWS = [
    {"entity_id": "eia860:2:W1", "name": "Test wind plant on land", "capacity_mw": 150, "tech": "wind", "state": "TX", "county": "Test", "date": "2028-06-01", "technology": "Onshore Wind Turbine"},
]


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class WholeState(unittest.TestCase):
    """IMP-01"""

    def test_under_a_picked_plants_name(self):
        html = draw("tech=land_based_wind&state=tx&proj=2-land_based_wind", ROWS)
        self.assertIn("Test wind plant on land", html)
        box = re.search(r'data-default="proj">(.*?)</p>', html, re.S).group(1)
        self.assertRegex(box, r'<span data-whole-state="proj"> ' + re.escape(WHOLE) + "</span>")
        self.assertLess(box.index(WHOLE), box.index('role="tooltip"'), "the words stand in the open, before the hover")
        head = re.search(r'data-project="2-land_based_wind">(.*?)</span></span>', html, re.S).group(0)
        self.assertIn("Test wind plant on land, Test County", head)
        self.assertIn(f'data-whole-state="head">{WHOLE}', head)

    def test_nothing_when_no_plant_is_picked(self):
        html = draw("tech=land_based_wind&state=tx", ROWS)
        self.assertNotIn("data-whole-state", html)
        self.assertNotIn(WHOLE, html)


class TheModelsDefaults(unittest.TestCase):
    """IMP-02: the file the two counts are made from"""

    def setUp(self):
        self.d = json.loads(read("site", "data", "forecast", "jedi_wind_property_tax.json"))

    def test_fifty_states_and_the_district_each_by_the_models_rule(self):
        st = self.d["states"]
        self.assertEqual(len(st), 51)
        for k, v in st.items():
            ratio, mill, per = v["assessment_ratio"], v["millage_per_1000"], v["taxes_per_mw_usd"]
            if ratio == "NA":
                want = "taxes_per_mw" if per else None
            else:
                want = "ratio_and_millage" if (ratio or 0) * (mill or 0) > 0 else None
            self.assertEqual(v["local_taxes_by"], want, k)

    def test_the_counts(self):
        st = {k: v for k, v in self.d["states"].items() if k != "DC"}
        with_tax = [k for k, v in st.items() if v["local_taxes_by"]]
        self.assertEqual((len(with_tax), len(st) - len(with_tax)), (33, 17))
        self.assertIsNone(self.d["states"]["DC"]["local_taxes_by"])
        by = lambda w: sum(1 for v in st.values() if v["local_taxes_by"] == w)  # noqa: E731
        self.assertEqual((by("ratio_and_millage"), by("taxes_per_mw")), (18, 15))
        # the four kinds the method note counts: only a ratio and a millage, both, taxes per MW under a ratio of 0, neither
        both = sum(1 for v in st.values() if v["local_taxes_by"] == "ratio_and_millage" and v["taxes_per_mw_usd"])
        zero = sum(1 for v in st.values() if not v["local_taxes_by"] and v["taxes_per_mw_usd"])
        neither = sum(1 for v in st.values() if not v["local_taxes_by"] and not v["taxes_per_mw_usd"])
        self.assertEqual((18 - both, both, zero, neither), (12, 6, 11, 6))
        self.assertEqual(st["TX"]["local_taxes_by"], "taxes_per_mw")
        self.assertIsNone(st["VA"]["local_taxes_by"])
        self.assertIn("impacts from these payments are not currently included in results", self.d["quote"])
        self.assertTrue(self.d["source_url"].startswith("https://www.nlr.gov/"))

    def test_the_method_note_is_corrected(self):
        note = re.sub(r"\s+", " ", read("docs", "methods", "economic_impact.md"))
        self.assertNotIn('JEDI\'s wind workbook says it "does not currently have default data for taxes per MW", and a tax figure', note)
        self.assertIn("it has local property taxes for 33 states and none for 17, nor for the District of Columbia", note)
        self.assertIn("(12 states have only these, 6 have both)", note)
        self.assertIn("(15 states)", note)
        self.assertIn("(11 states)", note)
        self.assertIn("a tax figure on this page comes from a statute or does not appear", note)


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class WindPropertyTax(unittest.TestCase):
    """IMP-02: the hover"""

    def test_a_wind_plants_operating_jobs_hover(self):
        d = json.loads(read("site", "data", "forecast", "jedi_wind_property_tax.json"))["states"]
        n = sum(1 for k, v in d.items() if k != "DC" and v["local_taxes_by"])
        t = tip(draw("tech=land_based_wind&state=tx"), "l-ojobs")
        self.assertIn(f"In {n} states the model also counts jobs from spending a property tax, in {50 - n} it counts none, so do not compare states.", t)
        self.assertIn("In 33 states the model also counts jobs from spending a property tax, in 17 it counts none, so do not compare states.", t)
        self.assertIn("A: Texas is one of the 33.", t)
        self.assertIn("impacts from these payments are not currently included in results", t)
        t = tip(draw("tech=land_based_wind&state=va"), "l-ojobs")
        self.assertIn("A: Virginia is one of the 17.", t)

    def test_no_such_words_for_another_technology(self):
        t = tip(draw("tech=utility_pv&state=tx&b_tech=natural_gas&b_state=tx"), "l-ojobs")
        self.assertNotIn("property tax", t)
        self.assertNotIn("do not compare states", t)


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class BeforeTexasExemption(unittest.TestCase):
    """IMP-03"""

    def test_the_sales_cell_and_the_total_of_a_texas_plant(self):
        for tech in ("natural_gas", "land_based_wind", "utility_pv"):
            html = draw(f"tech={tech}&state=tx")
            sales, total = cell(html, "sales"), cell(html, "pvtax")
            self.assertIn(f'data-before-exemption="plant"', sales, tech)
            self.assertIn(BEFORE + "</span>", sales, tech)
            self.assertIn("upper bound before that exemption", sales, tech + ": the state's words are the hover")
            self.assertIn("without property tax</span>", total, tech)
            self.assertIn(BEFORE + "</span>", total, tech)
            self.assertNotIn("before Texas", cell(html, "income"), tech)

    def test_none_once_a_share_is_typed_and_none_elsewhere(self):
        html = draw("tech=land_based_wind&state=tx&exempt=60")
        self.assertNotIn("before Texas", cell(html, "sales"))
        self.assertNotIn("before Texas", cell(html, "pvtax"))
        for q in ("tech=land_based_wind&state=ok", "tech=land_based_wind&state=mn", "tech=utility_pv&state=ca"):
            html = draw(q)
            self.assertNotIn("exemption of generating equipment", html, q)


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class HalfContractors(unittest.TestCase):
    """IMP-05"""

    def test_virginias_hover_holds_half_of_the_cells_figure(self):
        html = draw("tech=datacenter&state=va")
        raw = float(re.search(r'data-raw="([^"]+)"', cell(html, "ojobs")).group(1))
        t = tip(html, "l-ojobs")
        self.assertEqual(jobs_text(raw / 2), "546")
        self.assertIn(f"A: {jobs_text(raw / 2)} if half of the jobs on site are contractors, as the state's auditor found.", t)
        self.assertAlmostEqual(float(re.search(r'data-contractors-half="([^"]+)"', html).group(1)), raw / 2, places=6)
        # a larger site moves it: the figure is worked out, not typed
        html = draw("tech=datacenter&state=va&dmw=2000")
        raw2 = float(re.search(r'data-raw="([^"]+)"', cell(html, "ojobs")).group(1))
        self.assertNotAlmostEqual(raw2, raw, places=0)
        self.assertIn(f"A: {jobs_text(raw2 / 2)} if half of the jobs on site are contractors", tip(html, "l-ojobs"))

    def test_no_such_words_for_another_state(self):
        html = draw("tech=datacenter&state=tx")
        self.assertNotIn("contractors, as the state", tip(html, "l-ojobs"))
        self.assertNotIn("data-contractors-half", html)


class TheTexasReason(unittest.TestCase):
    """IMP-10: the note's reason"""

    def test_the_struck_reason_and_what_is_known(self):
        note = read("docs", "methods", "forecast.md")
        self.assertNotIn("while JEDI's Texas defaults buy part of them in the state, so the supply chain", note)
        self.assertIn("the model's default share of turbines, blades and towers made in a state is 0 for every state", note)
        self.assertIn("is not worked out here", note)
        self.assertIn("2,100 / 600 / 1,000 / 500 | 5,059 / 710 / 2,785 / 1,564 | 2.41 / 1.18 / 2.78 / 3.13", note, "the study's row stays")


if __name__ == "__main__":
    unittest.main()
