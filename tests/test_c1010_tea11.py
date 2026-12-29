"""Chain 1010, item TEA-11 (session 49101): the battery coverage problem, "with perfect foresight of energy prices".

Energy Research Warehouse (ERW). "Networks and money" question 4 asked in how many months a merchant battery's cash flow
could "at best" cover its debt, and answered "At best, in 26 of 101". The revenue is the seller tab's: energy only, with
perfect foresight of the day's prices. That is not the best a battery can do: it leaves out what a battery is paid to
hold reserves. "Storage and taxes" question 3 called the price spread "a battery's whole business" for the same reason.

Now the answer reads "With perfect foresight of energy prices, in <covered> of <months>", the words "at best" and "whole
business" are gone, the steps keep "optimistic and not an upper bound" (BAT-14), and the answer says that selling
reserves, which this revenue leaves out, would add months. On the ERW's own battery_stack_monthly the same battery
(ERCOT's hub average, 4 hours, foresight) with reserves covers 85 of 106 months, January 2018 to October 2026.

    python -m unittest tests.test_c1010_tea11 -v
"""

import csv
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAIN_TABLES = os.environ.get("ERW_TABLES") or os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA11(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = src("site", "lib", "problems.ts")
        cls.e4 = cls.p[cls.p.index('id: "e4"'):cls.p.index('const ev = "uri_2021";')]

    def test_the_answer(self):
        self.assertIn('answer: ["With perfect foresight of energy prices, in ", covered, " of ", n, "; it fell short in ", under, ".', self.e4)
        self.assertIn("It also sells reserves, which this revenue leaves out: that would add months.", self.e4)
        self.assertIn("could its cash flow cover that month's share, with perfect foresight of energy prices?", self.e4)

    def test_the_three_phrases_are_gone(self):
        words = "\n".join(ln for ln in self.p.split("\n") if not ln.strip().startswith("//"))
        for old in ("At best", "at best", "whole business", "an upper bound,", "the upper bound"):
            self.assertNotIn(old, words, old)
        self.assertIn("optimistic and not an upper bound", self.e4)                     # BAT-14's words stay

    def test_the_home_battery(self):
        self.assertIn("The price spread between hours is what a battery earns by moving energy, and a home battery's share of it is small: "
                      "what matters is scale. A grid battery also sells reserves.", self.p)

    def test_the_figures_keep_their_keys(self):
        self.assertIn('const n = mr(bat, "n", "months"), under = mr(bat, "under1", "months");', self.p)
        self.assertIn('line: [n, " - ", under, " = ", covered],', self.e4)
        self.assertIn('["Months covered: ", n, " - ", under, " = ", covered, "."]', self.e4)

    def test_reserves_add_months_on_the_stack_table(self):
        path = os.path.join(MAIN_TABLES, "battery_stack_monthly.csv")
        if not os.path.isfile(path):
            self.skipTest("battery_stack_monthly is not on this machine (set ERW_TABLES to read it)")
        # the default battery: 100 MW, debt service 6,783,357 USD a year, fixed O&M 22 USD per kW a year (site/lib/merchant.ts)
        need = 6_783_357 / 100 / 12 + 22_000 / 12
        total, energy = {}, {}
        with open(path, encoding="utf-8", newline="") as f:
            for line in f:
                if line.startswith("ercot:HB_HUBAVG,foresight_4h_revenue_total_usd_per_mw,") or line.startswith("ercot:HB_HUBAVG,foresight_4h_revenue_energy_usd_per_mw,"):
                    row = next(csv.reader([line]))
                    if row[2] <= "2026-10-01T00:00:00Z":
                        (total if "_total_" in row[1] else energy)[row[2]] = float(row[3])
        self.assertEqual(len(total), 106)
        self.assertEqual(sum(v >= need for v in total.values()), 85)
        self.assertGreater(sum(v >= need for v in total.values()), 26)                 # more months than on energy with foresight

    def test_no_em_dash(self):
        self.assertNotIn(chr(0x2014), self.p)


if __name__ == "__main__":
    unittest.main()
