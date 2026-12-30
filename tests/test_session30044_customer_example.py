"""Session 30044 (chain 970, row C990-16): /battery/customer opens on a published tariff, said to be an example, cleared by one button."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheExample(unittest.TestCase):
    def test_it_is_a_case_the_page_is_checked_against(self):
        lib = src("site", "lib", "customerbattery.ts")
        typed = dict(re.findall(r'(\w+): "([^"]*)"', re.search(r"typed: \{([^}]*)\}", lib).group(1)))
        cases = json.loads(src("replication", "battery_customer", "cases.json"))["cases"]
        case = next(c for c in cases if c["id"] == "seattle-md-city-tou")
        self.assertEqual(typed, case["typed"])
        self.assertIn(case["url"], src("site", "app", "battery", "customer", "page.tsx"))    # the calculator itself holds no address (session 88)
        self.assertTrue(case["read_utc"].startswith("2026-11-16"))
        self.assertIn("printed them on 16 November 2026", lib)

    def test_it_says_so_and_can_be_cleared(self):
        calc = src("site", "app", "battery", "customer", "Calc.tsx")
        self.assertIn("An example, not your bill:", calc)
        self.assertIn("onClick={() => setText(blank())}", calc)
        self.assertIn('{left > 0 ? "In this example" : "On your numbers"}', calc)
        self.assertIn("<Calc opensWith={EXAMPLE} />", src("site", "app", "battery", "customer", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
