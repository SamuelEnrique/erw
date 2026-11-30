"""Both published durations of the fleet on /cost-of-power/battery/awards (session 7705, 17 November 2026; entry 107,
decided by chain 795 on 29 November 2026).

Energy Research Warehouse (ERW). The question (docs/reviews/ruling-impact-battery-awards-2026-11-17.md, line 3): put both
durations of the fleet in the decisions tip "The model's figure beside the awards", the market monitor's and the EIA's?
The tip gives the monitor's own 1.83 hours (Potomac Economics, 2025 State of the Market Report, June 2026, pages 13 and
21, as docs/methods/shoulder.md quotes it) and the EIA's 1.55 (December 2025, 0.28 hours under it) and 1.65 (July 2026,
0.18 under it); no figure that stands moves. 31,500 MWh over 17,000 MW is 1.85 and is not the monitor's figure: both
numbers are floors ("more than").
The EIA's figures are pinned to the table they come from (storage_buildout_monthly, where it is on the machine:
warehouse/output, or the folder ERW_TABLES_DIR names); the monitor's is pinned to the words
shoulder.md quotes.

    python -m unittest tests.test_alt_battery_awards_3 -v
"""

import csv
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
DECISIONS = os.path.join(ROOT, "site", "app", "cost-of-power", "battery", "awards", "Decisions.tsx")


def decisions():
    with open(DECISIONS, encoding="utf-8") as f:
        return f.read()


class TheTip(unittest.TestCase):
    def test_both_durations_are_in_the_tip(self):
        s = decisions()
        self.assertIn("states its duration as 1.83 hours", s)
        self.assertIn("1.55 hours in December 2025, 0.28 under the monitor's, and 1.65 in July 2026, 0.18 under it", s)
        self.assertIn("pages 13 and 21", s)
        self.assertEqual((round(1.83 - 1.55, 2), round(1.83 - 1.65, 2)), (0.28, 0.18))
        with open(os.path.join(ROOT, "docs", "methods", "shoulder.md"), encoding="utf-8") as f:
            self.assertIn('"1.83 hours, up from 1.67 hours in 2024" | the same, pages 13 and 21', f.read())
        for page in ("page.tsx", "Offers.tsx", "RealTime.tsx", "Decisions.tsx"):
            with open(os.path.join(os.path.dirname(DECISIONS), page), encoding="utf-8") as f:
                text = f.read()
            self.assertNotIn("1.9 hours", text)
            self.assertNotIn("1.85 hours", text)


@unittest.skipUnless(os.path.exists(os.path.join(TABLES, "storage_buildout_monthly.csv")), "storage_buildout_monthly is not on this machine")
class TheTable(unittest.TestCase):
    def test_the_eia_figures_are_the_tables(self):
        got = {}
        with open(os.path.join(TABLES, "storage_buildout_monthly.csv"), encoding="utf-8") as f:
            rows = csv.reader(line for line in f if not line.startswith("#"))
            next(rows)
            for r in rows:
                if r[0] == "iso:ercot" and r[1] == "battery_operating_mwh_per_mw":
                    got[r[2][:7]] = float(r[3])
        self.assertEqual((round(got["2025-12"], 2), round(got["2026-07"], 2)), (1.55, 1.65))


if __name__ == "__main__":
    unittest.main()
