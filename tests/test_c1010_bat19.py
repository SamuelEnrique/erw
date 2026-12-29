"""Chain 1010, items BAT-19 with BIL-06, and BIL-05: "What a battery saves a customer" (/battery/customer).

Energy Research Warehouse (ERW).

  BAT-19, BIL-06  in sight, under the first sentence: "This is the saving on the bill, not a return: what the battery
                  costs is not counted. It is taken to be on the city's optional time-of-use rate already." The second
                  sentence is about the example the page opens on (Seattle City Light's time-of-use rates) and is drawn
                  while the example is on the page; the first is drawn with every result.
  BIL-05          the line under "How long your peak lasts", and beside a battery whose power is over a quarter of the
                  peak: "A bigger battery meets a longer peak, so it takes less off for each kW." The 85 percent of chain
                  795 is left (tests/test_c795_shave_85.py).

site/scripts/test-c1010-bat19.mjs draws the calculator in node, no build, and prints one line of results, one an item
(skipped where node or the site's packages are absent). The files are read here too.

    python -m unittest tests.test_c1010_bat19 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
NOT = "This is the saving on the bill, not a return: what the battery costs is not counted."
CITY = "It is taken to be on the city&apos;s optional time-of-use rate already."
BIG = "A bigger battery meets a longer peak, so it takes less off for each kW."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Drawn(unittest.TestCase):
    out = None

    @classmethod
    def setUpClass(cls):
        if not shutil.which("node") or not os.path.isdir(os.path.join(SITE, "node_modules")):
            raise unittest.SkipTest("node or the site's packages are not on this machine")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-bat19.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
        lines = [ln for ln in r.stdout.splitlines() if ln.startswith("{")]
        if not lines:
            raise AssertionError("the node script printed no result: " + r.stdout[-800:] + r.stderr[-2500:])
        cls.out = json.loads(lines[-1])

    def test_bat19_bil06_not_a_return(self):
        self.assertEqual(self.out.get("BAT-19"), "ok")

    def test_bil05_a_bigger_battery(self):
        self.assertEqual(self.out.get("BIL-05"), "ok")


class TheFiles(unittest.TestCase):
    def test_bat19_the_words_are_in_the_calculator(self):
        calc = src("site", "app", "battery", "customer", "Calc.tsx")
        self.assertIn(NOT, calc)
        self.assertIn(CITY, calc)

    def test_bil05_the_words_are_typed_once(self):
        lib = src("site", "lib", "customerbattery.ts")
        self.assertEqual(lib.count(BIG), 1)
        self.assertIn("export const BIGGER_SHARE = 0.25;", lib)
        self.assertIn("export const SHAVE_SHARE = 0.85;", lib)
        self.assertNotIn(BIG, src("site", "app", "battery", "customer", "Calc.tsx"))

    def test_the_method_note_says_both(self):
        note = src("docs", "methods", "battery_customer.md")
        self.assertIn(NOT, note)
        self.assertIn(BIG, note)

    def test_no_em_dash(self):
        for p in (("site", "lib", "customerbattery.ts"), ("site", "app", "battery", "customer", "Calc.tsx"),
                  ("site", "scripts", "test-c1010-bat19.mjs"), ("docs", "methods", "battery_customer.md")):
            self.assertNotIn(EM, src(*p), p)


if __name__ == "__main__":
    unittest.main()
