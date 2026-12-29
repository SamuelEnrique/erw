"""Chain 1010, items AIE-04, AIE-05, AIE-10 and AIE-11 (session 49101): four sentences of the brief for a lab's energy lead.

Energy Research Warehouse (ERW). docs/reviews/labs-brief-2026-12-24.md is a draft the owner may send to an AI lab. One
test a sentence; each count is read again from the file the brief names.

AIE-04  Under the table: "Where we did not write the questions, web search with code beat our connector: 38 and 39 of
        40 against 22 and 20." The table held the four numbers; no sentence said which way they point.
AIE-05  The revised questions: "Web search alone gave the current figure 31 times in 48, the old one 3 times, declined
        13 and was wrong once." It read "Web search alone gave it 31 times", which leaves a reader to think the other 17
        were old figures. The brief's own line on the connector's wrong answers is kept.
AIE-10  "and the time we read it, where the table keeps one": 44 of the 616 public tables keep no time of retrieval in
        their rows (counted on 29 December 2026), and a figure from one of them comes back without it.
AIE-11  The large-load statements: "AI research agents found them. Code then checked each figure's sentence against the
        saved document. Which stage a figure belongs to is the agents' reading."

    python -m unittest tests.test_c1010_labs_brief -v
"""

import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def brief():
    return src("docs", "reviews", "labs-brief-2026-12-24.md")


def counts(name, run, part="all"):
    return json.loads(src("docs", "benchmark", "run", name + ".json"))["runs"][run]["counts"][part]


class AIE04(unittest.TestCase):
    SENTENCE = "Where we did not write the questions, web search with code beat our connector: 38 and 39 of 40 against 22 and 20."

    def test_the_sentence_stands_under_the_table(self):
        b = brief()
        self.assertIn(self.SENTENCE, b)
        table_end = b.index("| Our connector only |")
        self.assertLess(table_end, b.index(self.SENTENCE))
        self.assertLess(b.index(self.SENTENCE), b.index("Two numbers are two runs."))

    def test_the_four_numbers_are_the_runs(self):
        web = [counts("outside2", r) for r in ("d4x", "d4y")]
        ours = [counts("outside2", r) for r in ("d3x", "d3y")]
        self.assertEqual([c["right"] for c in web], [38, 39])
        self.assertEqual([c["right"] for c in ours], [22, 20])
        self.assertEqual({c["of"] for c in web + ours}, {40})


class AIE05(unittest.TestCase):
    SENTENCE = "Web search alone gave the current figure 31 times in 48, the old one 3 times, declined 13 and was wrong once."

    def test_the_sentence_stands_in_the_revised_line(self):
        line = next(ln for ln in brief().split("\n") if ln.startswith("- **What gets revised.**"))
        self.assertIn(self.SENTENCE, line)
        self.assertNotIn("Web search alone gave it 31 times.", line)
        self.assertIn("The connector gave the current one all 48 times, in both runs, as web and code did.", line)      # what it had

    def test_the_brief_keeps_its_own_line_on_its_wrong_answers(self):
        self.assertIn("its five wrong answers in each run were given with confidence, and came from faults in our tables", brief())

    def test_the_four_counts_are_the_run(self):
        c = counts("round2", "a2x+b2x", "revised")
        wrong = sum(v for k, v in c.items() if k.startswith("wrong"))
        # an old figure is a wrong answer of a kind: the run counts it inside the wrong ones
        self.assertEqual((c["of"], c["right"], c["old figure"], c["declined"], wrong - c["old figure"]), (48, 31, 3, 13, 1))
        self.assertEqual(c["right"] + c["declined"] + wrong, c["of"])


class AIE10(unittest.TestCase):
    def test_the_words(self):
        b = brief()
        self.assertIn("Every figure comes back with its table, publisher, license and the time we read it, where the table keeps one, "
                      "and its vintage where the publisher gives one.", b)

    def test_the_connector_gives_no_time_where_the_rows_keep_none(self):
        import sys
        sys.path.insert(0, os.path.join(ROOT, "connector"))
        import erw_mcp as M

        class W:
            def terms(self, t): return []
            def method(self, t): return None
        self.assertIsNone(M._terms(W(), "a_table", [{"entity": "x", "value": "1"}])["retrieved"])
        self.assertEqual(M._terms(W(), "a_table", [{"retrieved_at": "2026-12-01T00:00:00Z"}])["retrieved"],
                         {"first": "2026-12-01T00:00:00Z", "last": "2026-12-01T00:00:00Z"})


class AIE11(unittest.TestCase):
    SENTENCES = ("AI research agents found them. Code then checked each figure's sentence against the saved document. "
                 "Which stage a figure belongs to is the agents' reading.")

    def test_the_sentences_stand_with_the_statements(self):
        para = next(ln for ln in brief().split("\n") if ln.startswith("**1. What grids and utilities say about large loads.**"))
        self.assertIn(self.SENTENCES, para)
        self.assertLess(para.index("341 statements from 124 public documents"), para.index(self.SENTENCES))
        self.assertLess(para.index(self.SENTENCES), para.index("Beside it stand 101 utility rules"))

    def test_the_method_note_says_the_same(self):
        note = src("docs", "methods", "large_load_statements.md")
        self.assertIn("each an AI research agent's", note)
        self.assertIn("a sentence, an address, a figure that stands in the sentence", note)


class ThePage(unittest.TestCase):
    def test_no_em_dash_and_still_a_draft_for_the_owner(self):
        b = brief()
        self.assertNotIn(chr(0x2014), b)
        self.assertIn("A draft for Samuel to send or not.", b)


if __name__ == "__main__":
    unittest.main()
