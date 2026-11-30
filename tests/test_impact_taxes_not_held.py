""""Taxes, present value" on /impact reads "not held" where no tax of a case is held (decided by chain 795 on 29 November
2026; entry 90 of docs/reviews/rulings-ranked-2026-11-17.md, first built in session 7706).

Energy Research Warehouse (ERW). The row adds only the taxes with a figure; where the sum is 0 and a tax is not held it
reads "not held", not USD 0 (site/lib/forecast.ts: pv.taxes is null; site/app/impact/Forecast.tsx gives the reason). Pinned
with the page's own model on every default case (technology and state) of wind, solar, gas and geothermal: 11 cases read so:
geothermal in Alaska, Florida, New Hampshire, Nevada, South Dakota, Tennessee, Texas and Wyoming, and wind, gas and solar
in New Hampshire. The page as it opens still reads USD 19.92 million, all of it sales tax.

    python -m unittest tests.test_impact_taxes_not_held -v
"""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from impact_cases import JEDI_CSV, M, ROOT, run_cases  # noqa: E402

TECHS = ["land_based_wind", "utility_pv", "natural_gas", "geothermal"]


@unittest.skipUnless(JEDI_CSV, "nlr_jedi_multipliers.csv is not on this machine")
class TaxesNotHeld(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(ROOT, "site", "data", "forecast", "sales_tax.json"), encoding="utf-8") as f:
            states = sorted(json.load(f)["states"])
        cls.f = run_cases([{"id": f"{t}|{s}", "tech": t, "state": s, "given": {}} for t in TECHS for s in states])

    def test_the_eleven_cases(self):
        nulls = sorted(k for k, v in self.f.items() if v["ok"] and v["pv"]["taxes"] is None)
        want = sorted([f"geothermal|{s}" for s in ("ak", "fl", "nh", "nv", "sd", "tn", "tx", "wy")] + [f"{t}|nh" for t in ("land_based_wind", "natural_gas", "utility_pv")])
        self.assertEqual(nulls, want)

    def test_the_page_as_it_opens(self):
        self.assertEqual(M(self.f["land_based_wind|tx"]["pv"]["taxes"]), 19.92)


if __name__ == "__main__":
    unittest.main()
