"""Chain 1010, item BAT-14: the battery model with perfect foresight is "optimistic and not an upper bound" wherever it is described.

Energy Research Warehouse (ERW). The battery page stopped calling its figures an upper bound after the audit of the
model (finding 6 of docs/reviews/battery-model-audit-2026-11-20.md: hourly prices and an empty start each day leave out
revenue a battery that foresaw the prices could earn; tests/test_audit_battery_6.py holds the page to it). The words
"upper bound" stayed in the builder, its download, the table's variables, the Ask page's briefing, two problems and the
older method note. The owner's list (chain 1010, BAT-14) names each place and the words: "optimistic and not an upper
bound". One line of the note is left as it is: the reserve stream's bound on the day-ahead awards, which is a bound.

  1. each place named holds the new words and no longer calls the foresight figures an upper bound;
  2. the download's license line is the line its builder writes;
  3. the Ask page's briefing and the script it is written from say the same of the table;
  4. the note's line on the reserve stream stands.

    python -m unittest tests.test_c1010_bat14 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EM = chr(0x2014)
NEW = "optimistic and not an upper bound"
YAMLS = ("battery_stack_monthly.yaml", "battery_stack_review_monthly.yaml", "battery_stack_stress_daily.yaml")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheBuilderAndItsDownload(unittest.TestCase):
    def test_the_export_script_and_line_13_of_the_download(self):
        script = src("warehouse", "derived", "battery_dispatch_export.py")
        self.assertIn(f"any battery earned: {NEW}", script)
        self.assertNotIn("an upper bound under perfect foresight", script)
        with open(os.path.join(ROOT, "site", "public", "battery", "erw_2026_battery_dispatch.csv"), encoding="utf-8") as f:
            head = [next(f).rstrip("\r\n") for _ in range(13)]
        line = head[12]
        self.assertTrue(line.startswith("# License: public. Derived by the ERW from ERCOT's public prices (https://www.ercot.com/help/terms). Not a forecast; not what any battery earned: "), line)
        self.assertIn(NEW, line)
        self.assertNotIn("an upper bound under perfect foresight", line)
        # the line is the one the script writes: its two pieces, joined
        a = script.index('"License: public. Derived by the ERW from ERCOT\'s public prices')
        b = script.index(",\n", script.index("any battery earned:", a))
        pieces = [x.strip().strip('"') for x in script[a:b].split("\n")]
        self.assertEqual("# " + "".join(pieces), line)
        self.assertNotIn(EM, line)

    def test_the_builder_of_the_table(self):
        script = src("warehouse", "derived", "battery_stack.py")
        self.assertIn(f"    foresight  perfect foresight, {NEW}: energy at the hourly real-time price", script)
        self.assertIn(f'"Strategies: foresight (perfect foresight, {NEW}: energy at the hourly mean of the real-time price, "', script)
        self.assertNotIn("the upper bound", script)

    def test_the_three_tables_variables(self):
        for name in YAMLS:
            y = src("warehouse", "metadata", "variables", name)
            self.assertIn(f"label: 'The strategy: foresight (perfect foresight, {NEW}) or dayahead (the day-ahead schedule, no real-time trading)'", y, name)
            self.assertNotIn("the upper bound", y, name)


class TheAskPage(unittest.TestCase):
    def test_the_briefing_and_its_script_say_the_same(self):
        words = f"What a battery could have earned (a model, {NEW}; not what real batteries earned), monthly since 2018-01, USD per MW of battery per month."
        spec = src("site", "lib", "chat", "spec_ercot.json")
        self.assertEqual(spec.count(words), 2, "the system text and the table's line")
        self.assertNotIn("a model, an upper bound", spec)
        self.assertIn(words, src("warehouse", "chat", "ercot.py"))
        self.assertNotIn("a model, an upper bound", src("warehouse", "chat", "ercot.py"))


class TheProblems(unittest.TestCase):
    def test_the_two_steps_of_the_battery_problem(self):
        lib = src("site", "lib", "problems.ts")
        self.assertIn(f"(one cycle a day with perfect foresight, {NEW}) less fixed O&M", lib)
        self.assertIn(f"the revenue is {NEW}", lib)
        self.assertNotIn("perfect foresight, an upper bound)", lib)
        self.assertNotIn("because the revenue is an upper bound", lib)

    def test_the_decision_under_the_problems(self):
        page = src("site", "app", "learn", "problems", "Decisions.tsx")
        self.assertIn(f"and the battery one cycle a day with perfect foresight, {NEW}.", page)
        self.assertNotIn("perfect foresight, an upper bound.", page)


class TheNote(unittest.TestCase):
    def test_three_lines_change_and_one_stands(self):
        note = src("docs", "methods", "battery_stack.md")
        self.assertIn(f"- **Perfect foresight (`foresight`), {NEW}.** Energy at the hourly mean of the real-time price", note)
        self.assertIn(f"- **Foresight.** Perfect foresight is {NEW}", note)
        self.assertIn(f"- **One sentence directly under the chart, not folded:** the figures are {NEW}: before 2024 they are mostly payment for holding reserves", note)
        self.assertNotIn("the upper bound.**", note)
        self.assertNotIn("Perfect foresight is an upper bound.", note)
        self.assertNotIn("the figures are an upper bound:", note)
        # left as it is: the reserve stream, where every MW offered clears at the day-ahead price, is a bound
        self.assertIn("- **Upper bound:** `battery_stack_monthly`, entity `ercot:HB_HUBAVG`", note)
        self.assertIn("clears: no battery can be paid more for the same day-ahead awards, so it is an upper bound.", note)
        for line in note.splitlines():
            if NEW in line:
                self.assertNotIn(EM, line)


if __name__ == "__main__":
    unittest.main()
