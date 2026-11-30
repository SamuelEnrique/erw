"""Session 11412 (chain 770, part E, the changes since the audits, /impact finding 4, words only): the CSP trough's
capacity factor hover gives the figure the field holds and says it is one California site's in every state.

Before, the hover printed csp_trough.json's 0.417478 while the field and the arithmetic use 0.4175 (defaults() rounds
to four places; the page's inputs key for /impact?tech=csp_trough&state=nd carries 0.4175), and it did not say that the
saved project's site (California, 7.65 kWh a square metre a day of direct sun) stands for every state: in North Dakota
the production tax (USD 1 a MWh, 57-33.2-04) falls on 100 x 8,760 x 0.4175 = 365,730 MWh a year as in Arizona. Drawn
with the site's own Forecast view (site/scripts/audit-changed-4-draw.mjs). No figure moves.
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TroughCapacityFactorHover(unittest.TestCase):
    def test_the_file_holds_one_california_figure(self):
        c = json.loads(read("site", "data", "forecast", "csp_trough.json"))
        self.assertEqual(c["capacity_factor"], 0.417478)
        self.assertIn("California, 7.65 kWh/m2/day", c["capacity_factor_source"]["cells"])
        self.assertEqual(round(c["capacity_factor"], 4), 0.4175)

    def test_the_page_draws_with_the_rounded_figure(self):
        figs = json.loads(read("replication", "impact", "page_figures.json"))
        case = next(x for x in figs["cases"] if x["id"] == "csp_trough_nd_az")
        for scen in ("a", "b"):
            self.assertEqual(case["inputs_key"][scen].split("|")[11], "0.4175")

    def test_the_hover_says_so(self):
        ui = read("site", "lib", "forecastui.ts")
        self.assertIn("Math.round(P.csp_trough.capacity_factor * 1e4) / 1e4", ui)
        self.assertIn("for the saved project's California site at 7.65 kWh a square metre a day of direct sun). The same figure in every state", ui)
        self.assertNotIn("(its workbook's ProjectData, at 7.65 kWh a square metre a day of direct sun). It sets", ui)


if __name__ == "__main__":
    unittest.main()
