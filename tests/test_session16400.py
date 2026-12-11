"""Chain 860, session 16400: window 2's row BW24.

The hover "CO2 method" under the battery tab's table, and the generator tab's, said "the warehouse holds no marginal
rates yet" directly above the row "CO2 ... at the marginal rate". Each now names the row under it where the marginal
file holds the case, and says no marginal rate is held for the case where it does not. The Decisions method note no
longer says the warehouse holds no marginal rates.
"""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class HoverNamesTheMarginalRow(unittest.TestCase):
    def test_battery_hover(self):
        sc = read(os.path.join(SITE, "app", "cost-of-power", "battery", "Scenarios.tsx"))
        self.assertNotIn("holds no marginal rates yet", sc)
        self.assertIn("not a marginal rate{carbonMarginal ? \"; the row under it gives the marginal rate", sc)
        self.assertIn("the warehouse holds no marginal rate for this battery.", sc)

    def test_seller_hover(self):
        sc = read(os.path.join(SITE, "app", "cost-of-power", "seller", "SellerScenarios.tsx"))
        self.assertNotIn("holds no marginal rates yet", sc)
        self.assertIn("the row under it gives the CO2 displaced at the marginal rate", sc)
        self.assertIn("the warehouse holds no marginal rate for this plant.", sc)

    def test_decision_note(self):
        note = read(os.path.join(ROOT, "docs", "methods", "decision_record.md"))
        self.assertNotIn("holds no marginal rates yet", note)
        self.assertNotIn("not its marginal rate", note)
        self.assertIn("EPA AVERT's marginal rate", note)

    def test_no_em_dash(self):
        for p in (os.path.join(SITE, "app", "cost-of-power", "battery", "Scenarios.tsx"),
                  os.path.join(SITE, "app", "cost-of-power", "seller", "SellerScenarios.tsx"),
                  os.path.join(ROOT, "docs", "methods", "decision_record.md")):
            self.assertNotIn(chr(0x2014), read(p), p)


if __name__ == "__main__":
    unittest.main()
