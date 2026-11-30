"""/explore/demand-growth: California's growth without the batteries' charging, beside the table's own (built as an
alternative by session 7709, 17 November 2026; decided by chain 795 on 29 November 2026, ranked entry 101).

Energy Research Warehouse (ERW). The question (docs/reviews/ruling-impact-demand-growth-2026-11-17.md, line 1):
California's growth counts the batteries' charging; add a second figure, demand less the charging? The CAISO
view adds a section with both rows for the windows CAISO's own data holds (site/lib/explore/demandgrowth.ts
chargingWindow and chargingWindows, the method note's rule; site/app/explore/demand-growth/Charging.tsx). Pinned with
the page's own library and component on replication/demand_growth/california_rows.csv (public rows copied unchanged
from eia930_demand_growth and shoulder_hours_monthly; site/scripts/alt-demand-growth-figures.mjs): June to December 2025
+2.81 percent with the charging (26,383 to 27,124 MW), -3.60 without (charging 1,690 MW); January to August 2026 +10.75
to +2.05 (charging 2,114 MW), as the impact file has them; the page's own second window is January to September 2026
(the months both tables hold), +10.23 to +1.69. No whole year is given: CAISO's own data starts in June 2025.

    python -m unittest tests.test_alt_demand_growth_1 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


class TheWords(unittest.TestCase):
    def test_retail_sales_agree_with_the_first_window_and_not_the_second(self):
        with open(os.path.join(SITE, "app", "explore", "demand-growth", "Charging.tsx"), encoding="utf-8") as f:
            c = f.read()
        with open(os.path.join(ROOT, "docs", "methods", "demand_growth.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertIn("retail sales agree with the first window and not with the second", c)
        self.assertIn("they fell 2.28 percent on the same months of {BASE}, as demand less the charging fell (-3.60 percent)", c)
        self.assertIn("they fell 2.90 percent, while demand less the charging rose 2.05 percent", c)
        self.assertIn("| June to December 2025 | +2.81 percent (26,383 to 27,124 MW) | 1,690 | -3.60 percent | -3.25 percent | -2.28 percent |", note)
        self.assertIn("| January to August 2026 | +10.75 percent (24,282 to 26,893 MW) | 2,114 | +2.05 percent | +2.13 percent | -2.90 percent |", note)
        self.assertIn("Retail sales agree with the first window and not with the second", note)
        for old in ("ruling alternative", "wip/alt-demand-growth", "Default on the site"):
            self.assertNotIn(old, c)


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or site/node_modules is not on this copy")
class TheSecondRow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/alt-demand-growth-figures.mjs"], cwd=SITE, capture_output=True, text=True, timeout=300)
        if p.returncode != 0:
            raise AssertionError(p.stderr[-2000:])
        cls.f = json.loads(p.stdout)

    def rounded(self, w):
        return (round(w["base"]), round(w["eia"]), round(w["charging"]), round(w["growth"], 2), round(w["less"], 2))

    def test_the_impact_files_two_windows(self):
        self.assertEqual(self.rounded(self.f["june_december_2025"]), (26383, 27124, 1690, 2.81, -3.60))
        self.assertEqual(self.rounded(self.f["january_august_2026"]), (24282, 26893, 2114, 10.75, 2.05))

    def test_a_month_without_caisos_own_data_gives_no_figure(self):
        self.assertIsNone(self.f["may_2025"])

    def test_the_windows_the_page_draws(self):
        self.assertEqual([(w["year"], w["months"][0], w["months"][-1]) for w in self.f["page"]], [(2025, 6, 12), (2026, 1, 9)])
        self.assertEqual(self.f["drawn"], {"windows": ["June to December 2025", "January to September 2026"], "less": ["-3.60", "+1.69"], "tip": True})


if __name__ == "__main__":
    unittest.main()
