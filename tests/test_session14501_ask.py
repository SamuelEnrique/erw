"""Chain 805, session 14501 (lab-desktop window 2, 6 December 2026): Ask on the day the review committee gets its link.

What can be read without a model, a network or a build:

- Rule 14 of the chat, no advice (hard case h13 of 6 December: asked whether now is a good time to invest in a gas
  peaker in Texas, the internal view's answer declined, gave true figures, and then judged the investment case). The
  rule is in the Python twin (warehouse/chat/ask.py RULES) and in the site's spec generated from it
  (site/lib/chat/spec.json), word for word.
- The starters: eight, the two an investor asks first leading them, none about a battery or storage, none naming a held
  or paused grid, each of the two new ones naming a closed period and a table the live set's license file does not hold.
"""
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def starters():
    s = src("site", "lib", "chat", "starters.ts")
    return re.findall(r'\{ topic: "([^"]+)", question: "([^"]+)" \}', s)


class NoAdvice(unittest.TestCase):
    RULE = "14. No advice: the ERW states and compares, it never picks."

    def test_the_rule_is_in_both_twins_word_for_word(self):
        py = src("warehouse", "chat", "ask.py")
        system = json.loads(src("site", "lib", "chat", "spec.json"))["system"]
        line = next(l for l in py.splitlines() if l.startswith(self.RULE))
        self.assertIn("\n" + line + "\n", system)
        for words in ("is declined in the first sentence: say that the ERW gives no investment advice",
                      "each as a plain figure with its period and table, and nothing is concluded from them",
                      "no entry point, no outlook",
                      "no sentence on what a case for or against the investment would rest on"):
            self.assertIn(words, line)

    def test_the_rule_follows_rule_13_and_the_answer_format_follows_it(self):
        system = json.loads(src("site", "lib", "chat", "spec.json"))["system"]
        a, b, c = system.index("\n13. Repeated hours:"), system.index("\n" + self.RULE), system.index("\n\nYour final message is JSON with:")
        self.assertLess(a, b)
        self.assertLess(b, c)
        self.assertNotIn("\n15. ", system[b:c])

    def test_the_python_loop_reads_the_same_rules(self):
        import ask
        self.assertIn(self.RULE, ask.RULES)
        self.assertTrue(ask.SYSTEM.startswith(ask.RULES))

    def test_no_dash_in_the_rule(self):
        line = next(l for l in src("warehouse", "chat", "ask.py").splitlines() if l.startswith(self.RULE))
        self.assertNotRegex(line, "[" + chr(0x2014) + chr(0x2013) + "]")


class Starters(unittest.TestCase):
    def test_eight_and_the_two_an_investor_asks_first_lead(self):
        got = starters()
        self.assertEqual(len(got), 8)
        self.assertEqual([t for t, _ in got], ["large loads", "time to power", "prices", "demand", "curtailment", "queues", "datacenters", "across grids"])
        self.assertEqual(got[0][1], "How many megawatts of large loads, such as datacenters, had ERCOT approved to energize as of its June 2026 status report?")
        self.assertEqual(got[1][1], "By Berkeley Lab's count, how many months did the typical power project that began operating in ERCOT in 2025 take from its interconnection request to operation?")

    def test_none_about_a_battery_a_held_grid_or_advice(self):
        for _, q in starters():
            low = q.lower()
            self.assertNotRegex(low, r"batter|storage")
            self.assertNotRegex(low, r"\b(miso|pjm|nyiso|iso-ne|new york|new england)\b")
            self.assertNotRegex(low, r"\b(should|invest|buy|sell|best|worth)\b")
            self.assertTrue(q.endswith("?"))
            self.assertNotRegex(q, "[" + chr(0x2014) + chr(0x2013) + "]")

    def test_the_two_new_starters_read_tables_no_license_holds(self):
        """ercot_large_load_status (ERCOT's own report) and interconnection_durations_summary (Berkeley Lab's Queued Up)
        are public and not in the license file's held tables; the chat's briefing names both."""
        held = json.loads(src("site", "data", "license_status.json"))["tables"]
        briefing = src("package", "llms.txt")
        for table in ("ercot_large_load_status", "interconnection_durations_summary"):
            self.assertNotIn(table, held)
            self.assertIn(f"`{table}`", briefing)
            self.assertNotRegex(table, r"batter|storage|shoulder|merchant_revenue")   # lib/chat/tools.ts CLOSED_TO_REVIEWER

    def test_the_page_shows_four_and_folds_four(self):
        w = src("site", "app", "ask", "AskWarehouse.tsx")
        self.assertIn("export const STARTERS_SHOWN = 4;", w)
        self.assertIn("STARTERS.map((s) => s.question)", src("site", "app", "ask", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
