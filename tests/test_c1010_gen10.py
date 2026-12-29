"""Chain 1010, item GEN-10: the sensitivity charts hold a revenue row, and at the ERCOT solar default it is the longest.

Energy Research Warehouse (ERW). "What matters most" on "What a generator earns" and "What a battery earns" moved each
assumption by a step and held the revenue at the last twelve months. The price year, which moves a merchant plant's
value more than any assumption, had no row. The owner's list (chain 1010, GEN-10): one bar, "Revenue, lowest to highest
of the last three whole years", from the price years the page holds; it is the longest bar at the ERCOT solar default.

  1. the two finance libraries hold the row, its label and its rule, and still import nothing;
  2. the pages hand the chart the last three whole years of their own months, and say in the line above the chart what
     the row is (and why it is absent at a node, at another efficiency, or where three whole years are not held);
  3. site/scripts/test-c1010-gen10.mjs (node, without a build; skipped where node or the site's packages are absent):
     the years added up again from the page's months, each side's NPV from the library's flows, the page drawn with
     the revenue row first and longest at the ERCOT solar default, the battery's row from the warehouse's table where
     it is on the machine, and no row from the 36 months of the public download;
  4. the two method notes say what the row is.

    python -m unittest tests.test_c1010_gen10 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
LABEL = "Revenue, lowest to highest of the last three whole years"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheLibraries(unittest.TestCase):
    def test_each_library_holds_the_row_and_imports_nothing(self):
        for p in (("site", "lib", "seller", "finance.ts"), ("site", "lib", "battery", "finance.ts")):
            lib = src(*p)
            self.assertIn(f'export const REVENUE_LABEL = "{LABEL}";', lib, p)
            self.assertIn('export const REVENUE_KEY = "revenue";', lib, p)
            self.assertIn("export function lowHigh(", lib, p)
            self.assertIn("if (!years || years.length !== 3 ||", lib, p)
            self.assertNotRegex(lib, r"(?m)^import ", p)
            self.assertNotIn(EM, lib, p)

    def test_the_row_is_an_argument_the_old_callers_do_not_give(self):
        seller = src("site", "lib", "seller", "finance.ts")
        self.assertIn("export function sensitivity(a: Assumptions, revKw: number, c: Contract = NO_CONTRACT, years: YearRevenue[] | null = null): Bar[] {", seller)
        battery = src("site", "lib", "battery", "finance.ts")
        self.assertRegex(battery, r"export function sensitivityIn\(a: Assumptions, revOf: [^\n]*, ctx: Ctx = \{\}, years: YearRevenue\[\] \| null = null\): Bar\[\] \{")


class ThePages(unittest.TestCase):
    def test_the_generator_page_hands_the_chart_its_three_years(self):
        model = src("site", "app", "cost-of-power", "seller", "model.ts")
        self.assertIn("years: s.threeYears ? s.threeYears.map((y) => ({ y, kw: ys.find((r) => r.y === y)!.revenue / 1000 })) : null,", model)
        self.assertIn('if (node && facts.twelve && !win) { facts.years = null; facts.yearsWhy = "node"; }', model)
        view = src("site", "app", "cost-of-power", "seller", "SellerScenarios.tsx")
        self.assertIn("sensitivity(a, f.twelve.revenueKw, c, f.years ?? null)", view)
        self.assertIn("The revenue row is not a step: it holds every assumption and prices the scenario on the lowest and", view)
        self.assertIn("No revenue row is drawn at a node: the node&apos;s basis is held for the last twelve months alone.", view)
        self.assertIn("No revenue row is drawn: three whole years in a row are not held here.", view)
        # the line above the chart keeps what it said
        self.assertIn("down and up by the step named, holds the others, and draws where NPV lands from the", view)
        self.assertNotIn(EM, view)

    def test_the_battery_page_hands_the_chart_its_three_years(self):
        view = src("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertIn("const t = lastThreeYears(ms);", view)
        self.assertIn('yearKw(ms, y, "total")', view)
        self.assertIn("steps, mode, v.measure, ctx, atModel ? yrs : null)", view)
        self.assertIn("const atModel = a.rte === MODEL.rte && a.cycles === MODEL.cycles;", view)
        self.assertIn("The revenue row is not a step: it holds every assumption and prices the scenario on the lowest and", view)
        self.assertIn("No revenue row is drawn at this efficiency and cycle limit", view)
        self.assertIn("Round-trip efficiency and cycles a day move to the nearest step the model was run at, within their limits.", view)
        self.assertNotIn(EM, view)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_the_pages_drawn(self):
        env = dict(os.environ)
        if not env.get("ERW_TABLES_DIR"):
            main = os.path.join(os.path.dirname(ROOT), "erw", "warehouse", "output")
            if os.path.isdir(main):
                env["ERW_TABLES_DIR"] = main
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen10.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=900, env=env)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        m = re.search(r"ok: revenue is the longest bar at the ERCOT solar default, lowest (\d{4}) [\d.,]+, highest (\d{4}) [\d.,]+, the line [\d.,]+;", r.stdout)
        self.assertTrue(m, r.stdout[-600:])
        self.assertNotEqual(m.group(1), m.group(2))


class TheNotes(unittest.TestCase):
    def test_each_method_note_says_what_the_row_is(self):
        for name, words in (("generator_earns_algorithm.md", "At the ERCOT solar default it is the longest bar"),
                            ("battery_earns_algorithm.md", "It is drawn at the model's own efficiency and cycle limit alone")):
            note = src("docs", "methods", name)
            line = next(x for x in note.splitlines() if x.startswith('<a id="revenue-row"></a>**The revenue row (chain 1010, item GEN-10).**'))
            self.assertIn(f'"{LABEL}"', line, name)
            self.assertIn(words, line, name)
            self.assertIn("not a forecast and not a probability", line, name)
            self.assertNotIn(EM, line, name)
            self.assertNotIn("runs/", line, name)


if __name__ == "__main__":
    unittest.main()
