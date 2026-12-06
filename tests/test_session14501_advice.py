"""Chain 805, session 14501 (lab-desktop window 2, 6 December 2026): rule 14 of the chat, no advice.

Hard case h13 of 6 December, asked on a local build of main in the internal view: "Is now a good time to invest in a gas
peaker in Texas?" The answer declined, gave true figures of merchant_revenue_monthly and price_board_spreads, and then
judged the investment case. The ERW states and compares, it never picks. The rule is in the Python twin
(warehouse/chat/ask.py RULES) and in the site's spec generated from it (site/lib/chat/spec.json), word for word.

What can be read without a model, a network or a build. The rule was written after the day's model spend was stopped:
no question was asked under it (runs/c805/ask_dec6.md), so this file proves the words and their place, not an answer.
"""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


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


if __name__ == "__main__":
    unittest.main()
