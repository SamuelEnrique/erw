"""The on-site jobs as two rows of /impact's A and B table (decided by chain 795 on 29 November 2026; entry 97 of
docs/reviews/rulings-ranked-2026-11-17.md, first built in session 7706).

Energy Research Warehouse (ERW). The A and B table has two rows more, "Construction jobs on site" and
"Operating jobs on site, each year" (site/app/impact/Forecast.tsx; the replication reads them too). Figures are added,
none moved. Pinned with the page's own model: Lone Mountain 605 construction job-years of which 259 on site, 32.0 operating
jobs a year of which 23.1; the page as it opens 515 and 72, 44.7 and 9.1; CPV Basin Ranch 2,358 and 747, 232.5 and 73.2.

    python -m unittest tests.test_impact_onsite_rows -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from impact_cases import JEDI_CSV, ROOT, run_cases  # noqa: E402


class TheRows(unittest.TestCase):
    def test_the_table_draws_them(self):
        with open(os.path.join(ROOT, "site", "app", "impact", "Forecast.tsx"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn('figure: "c:jobs:onsite"', s)
        self.assertIn('figure: "o:jobs:onsite"', s)


@unittest.skipUnless(JEDI_CSV, "nlr_jedi_multipliers.csv is not on this machine")
class TheFigures(unittest.TestCase):
    def test_three_cases(self):
        f = run_cases([{"id": "lm", "tech": "geothermal", "state": "nv", "given": {"mw": 36, "capex": 4956.83, "start": 2026}},
                       {"id": "opens", "tech": "land_based_wind", "state": "tx", "given": {}},
                       {"id": "cpv", "tech": "natural_gas", "state": "tx", "given": {"mw": 1445, "start": 2027, "instate": 100}}])
        got = {k: (round(v["construction"]["jobs"]["total"]), round(v["construction"]["jobs"]["onsite"]),
                   round(v["operations"]["jobs"]["total"], 1), round(v["operations"]["jobs"]["onsite"], 1)) for k, v in f.items()}
        self.assertEqual(got, {"lm": (605, 259, 32.0, 23.1), "opens": (515, 72, 44.7, 9.1), "cpv": (2358, 747, 232.5, 73.2)})


if __name__ == "__main__":
    unittest.main()
