"""Sessions 13070 to 13072 (chain 800, desktop window 1): the portable laptop's audit rows LA5 to LA8 of 5 December 2026
(docs/state/landing_request_window1.md).

- LA5: /start's line on Thesis Builder's runs and the Run box on /thesis say the same thing, from one function
  (site/lib/thesis/runwords.ts) and the one constant of site/lib/reviewer.ts; its node test is run here.
- LA6: the compute calculator on /cost-of-power?view=grids draws one table: the server's at the defaults, the
  calculator's own once an input differs, in the same columns, order and rounding; the MWh are said once.
- LA7: the view's paragraphs are at most 68 characters a line.
- LA8: the method sentences under the five blocks are hover tips, word for word; the source lines stay.
"""
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class ThesisWords(unittest.TestCase):
    def test_both_pages_read_the_one_function(self):
        start = src("site", "lib", "start.ts")
        # session 14100 (Samuel's ruling B1 of 6 December 2026): /start no longer promises Thesis runs
        self.assertNotIn("import { thesisRuns }", start)
        self.assertNotIn("Thesis Builder starts", start)
        self.assertIn("export const THESIS_REVIEW_CAP: number | null = null;", start)
        form = src("site", "components", "thesis", "RunForm.tsx")
        # session 14502 (Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer, so the Run box no longer says
        # a count of runs (runBoxLine, runBoxValue); it reads the switch and its one line from the same module
        self.assertIn('import { REVIEWER_RUNS_OFF, runsOffWords } from "@/lib/thesis/runwords";', form)
        self.assertNotIn("runBoxLine", form)
        self.assertNotIn("runBoxValue", form)
        # the old words typed in the form are gone from it (they live in runwords.ts)
        self.assertNotIn("runs left with this link", form)
        # runwords.ts imports nothing: the Run box is drawn in the browser
        words = src("site", "lib", "thesis", "runwords.ts")
        self.assertIsNone(re.search(r"^import ", words, re.M))

    def test_node_tests_pass(self):
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not on the path")
        r = subprocess.run([node, "--no-warnings", "--import", "./scripts/alias-register.mjs", "scripts/test-thesis-runwords.mjs"],
                           cwd=SITE, capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("6 tests passed", r.stdout)   # session 14000: the fold's short count (runBoxValue) is the sixth


class GridByGrid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = src("site", "app", "cost-of-power", "GridsView.tsx")
        cls.charts = src("site", "app", "cost-of-power", "charts.tsx")

    def test_la6_one_table(self):
        # the server's table is handed to the calculator, drawn while every input is at its default
        self.assertEqual(self.view.count("<Calculator "), 1)
        self.assertIn("fixed={", self.view)
        self.assertIn("atDefaults && fixed ? fixed :", self.charts)
        self.assertIn("mw === DEFAULTS.mw && lf === DEFAULTS.loadFactor && period === \"run\" && runDays === DEFAULTS.days", self.charts)
        # the same rounding as the server's table, and its order (no sort by price)
        self.assertIn("usdShort(r.eFlat * r.flat)", self.charts)
        self.assertIn("shown(r.flat)", self.charts)
        self.assertNotIn("a.flat ?? Infinity", self.charts)
        self.assertIn("export function usdShort(", src("site", "lib", "cost.ts"))
        self.assertNotIn("function usdShort(", self.view)
        # the check keys of the defaults' table are kept
        for key in ("cop|flat_cost|", "cop|flat_price|", "cop|cheap_cost|", "cop|cheap_price|", "cop|energy|"):
            self.assertIn(key, self.view)
        # the MWh under the calculator only for inputs that differ (at the defaults the sentence above says them)
        self.assertNotIn("Energy: {usd(", self.charts)
        self.assertIn("For these inputs:", self.charts)

    def test_la7_measure(self):
        self.assertIn('<p className="mt-1 max-w-[68ch] text-sm">\n              Latest complete month,', self.view)
        self.assertIn('<p className="max-w-[68ch] text-sm">\n                    In {p.last}:', self.view)
        self.assertIn('<p className="mb-2 max-w-[68ch] text-sm" data-cop-assumptions="1">', self.view)
        self.assertNotIn("max-w-3xl text-sm", self.view)

    def test_la8_method_sentences_in_tips(self):
        self.assertNotIn(" note=", self.view)
        for words in ("Hub prices from the ISO price tables; hourly demand from EIA-930 (the per-BA workbooks).",
                      "ERCOT HB_HUBAVG from ercot_all_hub_prices_history and iso_rtm_hub_prices; ERCO demand from EIA-930.",
                      "The mean real-time price of each local hour of day, per month, the last 12 months each hub holds.",
                      "Flat: the hub's real-time simple mean in the ranked month; cheapest 80 percent: the hourly profile's cheapest hour-of-day cells of that month."):
            self.assertIn(words, self.view)
        self.assertEqual(self.view.count("<Cite tables="), 5)
        self.assertEqual(self.view.count("tip={{ id: \"cop-grids-src-"), 4)
        # the calculator's grey line is gone; "Wholesale energy only, at the ISO's main hub" is said in ink above
        self.assertNotIn("text-xs text-muted\">\n        Energy", self.charts)
        self.assertIn("Wholesale energy only, at the ISO&apos;s main hub.", self.view)
        cite = src("site", "components", "Cite.tsx")
        self.assertIn("{tip ? <Tip label={tip.label} id={tip.id}>{tip.words}</Tip> : null}", cite)

    def test_the_calculators_energy_is_never_held(self):
        # session 13074: cop|energy is arithmetic on the page's own defaults (check-values recomputes it without a table);
        # asked as cost_of_power_monthly's with no entity it printed "license needed MWh" to a reviewer
        num = src("site", "components", "Num.tsx")
        self.assertIn('if (head === "cop" && p[1] === "energy") return null;', num)
        self.assertLess(num.index('if (head === "cop" && p[1] === "energy") return null;'), num.index("else if (head in KEY_TABLE) table = KEY_TABLE[head];"))
        cv = src("site", "scripts", "check-values.mjs")
        self.assertIn("return mw * lf * 24 * days * share;", cv)

    def test_no_dash_in_the_files_written(self):
        for parts in (("site", "lib", "thesis", "runwords.ts"), ("site", "lib", "start.ts"), ("site", "components", "thesis", "RunForm.tsx"),
                      ("site", "app", "cost-of-power", "GridsView.tsx"), ("site", "app", "cost-of-power", "charts.tsx"),
                      ("site", "components", "Cite.tsx"), ("site", "components", "Num.tsx"), ("site", "lib", "cost.ts"), ("site", "scripts", "test-thesis-runwords.mjs"),
                      ("tests", "test_session13072_la.py")):
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


if __name__ == "__main__":
    unittest.main()
