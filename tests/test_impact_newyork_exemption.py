"""New York's sales tax exemption on /impact, the machinery's share only (decided by chain 795 on 29 November 2026;
entry 1 of docs/reviews/rulings-ranked-2026-11-17.md, first built in session 7706).

Energy Research Warehouse (ERW). New York's exemption (site/data/forecast/sales_exemptions.json) is wind 66.9, solar 67.2,
gas 58.3 percent of the tax on a plant's taxable purchases, as for Pennsylvania and the others, and 0 for geothermal, whose
machinery share is not held; until then it was 100 percent. Pinned with the page's own model, each technology's
default plant: sales and use tax from USD 0 to 8.66 million (wind, 200 MW), 4.81 million (solar, 150 MW), 29.56 million (gas, 1,227 MW); taxes, present value
wind 4.17 to 12.83 million, solar 7.08 to 11.89 million, gas 23.55 to 52.14 million.

    python -m unittest tests.test_impact_newyork_exemption -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from impact_cases import JEDI_CSV, M, run_cases  # noqa: E402


@unittest.skipUnless(JEDI_CSV, "nlr_jedi_multipliers.csv is not on this machine")
class NewYorkMachineryShare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f = run_cases([{"id": t, "tech": t, "state": "ny", "given": {}} for t in ("land_based_wind", "utility_pv", "natural_gas")])

    def test_the_sales_tax_appears(self):
        got = {t: (self.f[t]["x"]["mw"], M(self.f[t]["sums"]["sales"])) for t in self.f}
        self.assertEqual(got, {"land_based_wind": (200, 8.66), "utility_pv": (150, 4.81), "natural_gas": (1227, 29.56)})

    def test_taxes_present_value(self):
        got = {t: M(self.f[t]["pv"]["taxes"]) for t in self.f}
        # chain 1010, IMP-07: solar's was 11.89. Its operating spending now defaults to 42 percent of JEDI's (EIA's running
        # cost without the land lease), so the income tax on its operating earnings falls; its sales tax above is as it was
        self.assertEqual(got, {"land_based_wind": 12.83, "utility_pv": 10.25, "natural_gas": 52.14})


if __name__ == "__main__":
    unittest.main()
