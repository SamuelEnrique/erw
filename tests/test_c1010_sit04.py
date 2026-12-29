"""Chain 1010, item SIT-04 (lane "sit", session 49101): a flexible load "may turn off in up to 100 hours a year,
chosen the day before".

Energy Research Warehouse (ERW). "Your load" on /cost-of-power called its flexible load one that "turns off in the 100
most expensive hours of each year". That is the foreseen figure, not the load the page prices: the page's load follows
a rule an operator could follow. Each day it is off in the hours whose day-ahead price, published the day before, is at
or above a threshold set from the prior 30 days, until its budget of hours for the year is used (lib/datacenter.ts,
ruleWeights). It does not know which hours of the year will be the most expensive, and it missed most of them (the
recorded film's own note: 38 of the 100 dearest). The words now say what the load does.

The owner's list gives the test: no string holds "most expensive hours".

    python -m unittest tests.test_c1010_sit04 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
WORDS = "may turn off in up to 100 hours a year, chosen the day before"
SCRIPT = """
const L = await import('./lib/datacenter.ts');
const W = await import('./scripts/datacenter-ways.mjs');
const x = (q) => L.inputsOf(q, W.INDEX);
process.stdout.write(JSON.stringify({
  runs: L.RUNS,
  hours: L.loadWords(x({ run: 'hours' })), hours250: L.loadWords(x({ run: 'hours', n: '250', mw: '40' })),
  share: L.loadWords(x({ run: 'share' })), flat: L.loadWords(x({})), shift: L.loadWords(x({ run: 'shift' })),
  rule: L.ruleWords({ run: 'hours', n: 100, pct: 0, shift: 0 }),
}));
"""
# every file that words the load of "Your load": the library, the page's folder and its checks, and the method notes
WALKED = [("site", "lib", "datacenter.ts"), ("site", "lib", "datacenter"), ("site", "app", "cost-of-power"), ("site", "app", "start"),
          ("docs", "methods", "datacenter_cost.md"), ("docs", "methods", "datacenter_pays_algorithm.md")]
CHECKS = [("site", "scripts", n) for n in ("check-datacenter-scenarios.mjs", "check-datacenter.mjs", "check-datacenter-face.mjs", "test-datacenter-rule.mjs",
                                           "test-datacenter.mjs", "test-datacenter-finance.mjs", "datacenter-ways.mjs", "datacenter-page-figures.mjs")]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def files():
    for p in WALKED + CHECKS:
        full = os.path.join(ROOT, *p)
        if os.path.isfile(full):
            yield full
            continue
        for base, _, names in os.walk(full):
            for n in names:
                if n.endswith((".ts", ".tsx", ".mjs", ".md")):
                    yield os.path.join(base, n)


class NoStringSaysMostExpensiveHours(unittest.TestCase):
    def test_no_file_of_the_page_holds_the_words(self):
        seen, bad = 0, []
        for f in files():
            seen += 1
            with open(f, encoding="utf-8") as h:
                text = h.read()
            for i, line in enumerate(text.split("\n"), 1):
                if "most expensive hours" in line or "most expensive ${" in line:
                    bad.append(f"{os.path.relpath(f, ROOT)}:{i}")
        self.assertGreater(seen, 30)
        self.assertEqual(bad, [])

    def test_the_two_ways_of_the_scenarios_are_worded_from_one_place(self):
        model = src("site", "app", "cost-of-power", "model.ts")
        self.assertIn("may turn off in up to ${y.n.toLocaleString(\"en-US\")} hours a year, chosen the day before", model)
        self.assertIn("percent of the year's hours, chosen the day before", model)

    def test_the_built_pages_check_reads_the_new_words(self):
        check = src("site", "scripts", "check-datacenter-scenarios.mjs")
        self.assertEqual(check.count(WORDS), 2)

    def test_the_method_note_says_what_the_load_does(self):
        cost = src("docs", "methods", "datacenter_cost.md")
        self.assertIn(WORDS, cost)
        self.assertNotIn(chr(0x2014), cost)


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "needs node and site/node_modules")
class TheWordsOfTheLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", SCRIPT], cwd=SITE, capture_output=True, text=True, timeout=600, encoding="utf-8")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.d = json.loads(r.stdout)

    def test_the_sentence_of_the_default_flexible_load(self):
        d = self.d
        self.assertEqual(d["hours"], "A 100 MW load that " + WORDS)
        self.assertEqual(d["hours250"], "A 40 MW load that may turn off in up to 250 hours a year, chosen the day before")
        self.assertEqual(d["share"], "A 100 MW load that may turn off in up to 5 percent of the year's hours, chosen the day before")
        self.assertEqual(d["flat"], "A flat 100 MW load")

    def test_the_choices_of_the_form(self):
        runs = self.d["runs"]
        self.assertEqual(runs["hours"], "Flexible: may turn off in a number of hours a year, chosen the day before")
        self.assertEqual(runs["share"], "Flexible: may turn off in a share of the year's hours, chosen the day before")
        for k, v in runs.items():
            self.assertNotIn("most expensive", v, k)

    def test_the_rule_in_words_still_says_how_the_hours_are_chosen(self):
        # the hover that states the rule in full is unchanged: the day-ahead price against the prior 30 days, and the budget
        rule = self.d["rule"]
        self.assertIn("day-ahead", rule)
        self.assertIn("100 hours", rule)
        for k in ("hours", "hours250", "share", "shift", "flat", "rule"):
            self.assertNotIn("most expensive", self.d[k], k)


if __name__ == "__main__":
    unittest.main()
