"""Session 11412 (chain 770, part E, the changes since the audits, /impact finding 2, words only): the page names the
right study for biopower's and the CSP trough's defaults.

Before: forecastui.ts's aeo() names the study of a technology's capital cost case from its source_url, but
forecastdata.ts's params() dropped source_url from eia_capex when it slimmed the file for the browser, so biopower's
size, capital cost and life hovers said "capital cost study for AEO2025" while its case is the AEO2020 study's (drawn
with the site's own Forecast view, site/scripts/audit-changed-2-draw.mjs: "EIA's case size for this technology, 50 MW
(capital cost study for AEO2025, case 13)"). The page's source line named only EIA's study for AEO2025 for capital cost,
construction time and life, which biopower (AEO2020) and the CSP trough (NREL's reference plant, JEDI's construction
year) do not take; and the Operating spending hover said JEDI's costs are "of 2010 to 2017", while the trough's model is
in 2009 dollars (jedi_costs.json). No figure moves.
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class StudiesNamed(unittest.TestCase):
    def test_params_keep_the_study_address(self):
        src = read("site", "lib", "forecastdata.ts")
        self.assertIn("source_url: (v as unknown as { source_url?: string }).source_url", src)
        ui = read("site", "lib", "forecastui.ts")
        self.assertIn('includes("AEO2020") ? "AEO2020" : "AEO2025"', ui)
        capex = json.loads(read("site", "data", "forecast", "eia_capex.json"))["technologies"]
        self.assertIn("AEO2020", capex["biopower"]["source_url"])
        self.assertNotIn("source_url", capex["coal"])  # coal's study is the AEO2025 one aeo() falls back to

    def test_the_source_line_names_the_three_studies(self):
        page = read("site", "app", "impact", "page.tsx")
        self.assertIn("for biopower, <a href=\"https://www.eia.gov/analysis/studies/powerplants/capitalcost/pdf/capital_cost_AEO2020.pdf\"", page)
        self.assertIn("NREL&apos;s parabolic trough reference plant</a> (NREL/TP-550-47605, 2010) and JEDI&apos;s one construction year", page)

    def test_the_operating_spending_hover_follows_each_model(self):
        ui = read("site", "lib", "forecastui.ts")
        self.assertNotIn("costs of 2010 to 2017", ui)
        self.assertIn("in this model's ${P.jediCosts.technologies[t]?.dollar_year", ui)
        self.assertIn("(JEDI's models' costs are of 2009 to 2017)", ui)
        years = {t: v["dollar_year"] for t, v in json.loads(read("site", "data", "forecast", "jedi_costs.json"))["technologies"].items()}
        self.assertEqual((min(years.values()), max(years.values())), (2009, 2017))


if __name__ == "__main__":
    unittest.main()
