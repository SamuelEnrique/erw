"""Chain 1010, Part 2, item QRY-12 (lane "sit", session 49101): the Ireland finding names the statistics office's 2025.

Energy Research Warehouse (ERW). Chain 920 kept the finding "In 2024 Ireland's data centres used 21% of its
electricity" (docs/state/c920/candidates.md, T1), worked out from Eurostat's rows: 2024 is the newest year Eurostat
gives. Ireland's Central Statistics Office has since published 2025, on its own measure, and the finding now says so
in the owner's words:

    "Ireland's own statistics office puts 2025 at 23 percent."

  1. the sentence stands in the finding's own words (the "Finding" line of T1, from which a post is written), with the
     office's release, its date, its address and the office's line as printed;
  2. the office's figure is not set on Eurostat's line: the cautions say it is of metered electricity, another measure,
     and that the office's 2024 is 22 where Eurostat's rows give 21.2 of final consumption;
  3. the finding's own figures stand as its file gives them (docs/state/c920/answers/q356.csv worked again);
  4. the two film specs still draw 2020 to 2024 alone: a film's words change only with a render, and the finding says
     so.

    python -m unittest tests.test_c1010_qry12 -v
"""

import importlib.util
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SENTENCE = "Ireland's own statistics office puts 2025 at 23 percent."
URL = "https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/"
PRINTED = "% of metered electricity consumed by data centres, 5% in 2015, 22% in 2024, 23% in 2025"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def t1():
    s = src("docs", "state", "c920", "candidates.md")
    a = s.index("**T1 (kept). In 2024 Ireland's data centres used 21% of its electricity")
    return s[a:s.index("**T2 (kept).", a)]


def line(block, name):
    m = re.search(rf"^- \*\*{re.escape(name)}:\*\* (.*)$", block, re.M)
    if not m:
        raise AssertionError(f"T1 holds no line {name}")
    return m.group(1)


def worked():
    """The finding's figures from its own file, by its own script."""
    here = os.path.join(ROOT, "docs", "state", "c920", "answers")
    spec = importlib.util.spec_from_file_location("c920_q356", os.path.join(here, "q356.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.compute(mod.rows(os.path.join(here, "q356.csv")), mod.SPEC)


class TheFinding(unittest.TestCase):
    def test_the_sentence_stands_in_the_findings_words(self):
        f = line(t1(), "Finding")
        self.assertIn("then Germany at 4.2%. " + SENTENCE, f)
        self.assertEqual(f.count(SENTENCE), 1)

    def test_the_offices_figure_is_typed_with_its_release_and_address(self):
        f = line(t1(), "Finding")
        after = f[f.index(SENTENCE):]
        self.assertIn('The Central Statistics Office, "Data Centres Metered Electricity Consumption 2025", its release of 7 July 2026', after)
        self.assertIn(URL, after)
        self.assertIn(f'"{PRINTED}"', after)
        # the sentence's two numbers are the line's
        self.assertRegex(PRINTED, r"23% in 2025$")

    def test_the_cautions_keep_the_two_measures_apart(self):
        c = t1()
        care = c[c.index("- **Be careful about:**"):c.index("- **Readers:**")]
        self.assertIn("The statistics office's 23 percent for 2025 is of metered electricity, its own measure, and its 2024 is 22 percent where Eurostat's rows "
                      "give 21.2 of final consumption: say whose figure each is, and set neither on the other's line", care)
        # what was there stays
        self.assertIn('2024 is the newest year: "in 2024", never "now"', care)
        self.assertIn("Eurostat counts data centres by their industry code", care)

    def test_the_findings_own_figures_stand_as_its_file_gives_them(self):
        f, got = line(t1(), "Finding"), worked()
        self.assertIn(f"{got['dc_share_2024']:.1f}% of the electricity the country used (final consumption)", f)
        self.assertIn(f"up from {got['dc_share_2020']:.1f}% in 2020", f)
        self.assertIn(f"{got['dc_2024'] / 1e6:.2f} million MWh", f)
        self.assertIn(f"{got['dc_vs_homes_2024']:.0f}% as much as all of Ireland's homes together", f)
        # the caution's Eurostat figure is that one, and the office's 2024 is another number
        self.assertEqual(f"{got['dc_share_2024']:.1f}", "21.2")
        self.assertNotEqual(round(got["dc_share_2024"]), 22)

    def test_the_films_draw_eurostats_years_alone_and_the_finding_says_so(self):
        for name in ("ie_run", "ie_bars"):
            spec = src("motion", "specs", "posts", "c920", f"{name}.json")
            self.assertNotIn("2025", json.dumps(json.loads(spec).get("x", [])), name)
            self.assertNotIn("statistics office", spec, name)
        films = line(t1(), "Stills and films")
        self.assertIn("Neither draws the office's 2025 figure: a film's words change only with a render and its layout check", films)


if __name__ == "__main__":
    unittest.main()
