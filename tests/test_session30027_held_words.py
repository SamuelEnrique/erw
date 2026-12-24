"""Session 30027 (chain 970): a page does not say the warehouse lacks what it holds.

Found by reading every blank of the 194 pages beside its own stated reason: /grid/isone, /grid/nyiso and /grid/miso said
their hub prices were not in the warehouse (they are held for a license, MISO's paused); /policy?view=week said
"not held yet" over a table held for a license; /grid/caiso said it over a series that is held and not drawn, on purpose.
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, "site", *p), encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


class Words(unittest.TestCase):
    def test_a_held_grids_prices_say_license_needed(self):
        cost = src("components", "grid", "YourGrid.tsx").split("function Cost(")[1].split("\nfunction ")[0]
        held, lacks = cost.index("licenseHeldGrid(g.iso)"), cost.index("'s hub prices`} where=")
        self.assertLess(held, lacks)
        self.assertIn('g.iso === "MISO" ? "paused while terms are reviewed" : LICENSE_NEEDED', cost)

    def test_californias_withheld_series_is_not_called_not_held(self):
        # session 133's short placeholder with the reason on hover stays; its word is what is so
        self.assertEqual(src("components", "grid", "MixView.tsx").count('withheld ? <Missing why={caiso} words="not drawn" />'), 2)

    def test_the_policy_week_words_a_held_table(self):
        data = src("lib", "policyweekdata.ts")
        self.assertIn("isLicenseReason(reason)", data)
        self.assertIn("words: LICENSE_NEEDED", data)
        self.assertIn('words={m.words ?? "not held yet"}', src("app", "policy", "WeekView.tsx"))


if __name__ == "__main__":
    unittest.main()
