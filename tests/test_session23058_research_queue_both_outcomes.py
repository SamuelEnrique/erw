"""Chain 910 (session 23058): both outcomes of a queue asked together go to the queue outcomes answer (the seventh thirty's ia04).

"Of the solar capacity that has left CAISO's interconnection queue, how much was built and how much was withdrawn?" named no share
word and was given the withdrawn projects alone by the queue answer. It now goes to q_queue_outcomes, which gives the share that reached
operation and the share that withdrew; q_queue_mw reads "built" as the completed status (it gave the active ones), and refuses by name a
question that names two statuses. Picks and the question reader only: no table is read, no model is called.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_queue_mw  # noqa: E402
from research_common import NoData  # noqa: E402


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)[0]
    return getattr(got, "NAME", None)


class ThePick(unittest.TestCase):
    def test_both_outcomes_go_to_the_outcomes_answer(self):
        for q in ("Of the solar capacity that has left CAISO's interconnection queue, how much was built and how much was withdrawn?",
                  "Of the battery storage projects that left ERCOT's interconnection queue, how many were completed and how many withdrawn?",
                  "How much wind capacity has left the Southwest Power Pool's interconnection queue, built against withdrawn?",
                  "How many MW in CAISO's interconnection queue were completed and how many withdrawn?",
                  "How many solar projects in CAISO's queue were withdrawn, and how many built?"):
            self.assertEqual(pick(q), "queue_outcomes", q)

    def test_one_status_stays_with_the_queue_answer(self):
        for q in ("How many solar projects in CAISO's interconnection queue were built?",
                  "How many solar projects have withdrawn from CAISO's interconnection queue?",
                  "How many MW are active in CAISO's interconnection queue?",
                  "How many projects are completed and active in ERCOT's interconnection queue?"):
            self.assertEqual(pick(q), "queue_mw", q)


class TheReader(unittest.TestCase):
    def test_built_is_the_completed_status(self):
        for q in ("How many solar projects in CAISO's interconnection queue were built?",
                  "How many battery projects in ERCOT's interconnection queue came online?"):
            self.assertEqual(q_queue_mw.read_question(q)[2], "completed", q)
        self.assertEqual(q_queue_mw.read_question("How many MW are active in CAISO's interconnection queue?")[2], "active")

    def test_two_statuses_are_refused_by_name(self):
        for q, words in (("How many solar projects in CAISO's queue were built and how many withdrawn?", "both the completed and the withdrawn"),
                         ("How many projects are completed and active in ERCOT's interconnection queue?", "two statuses of a queue (active and completed)"),
                         ("How many projects are active and withdrawn in CAISO's interconnection queue?", "two statuses of a queue (active and withdrawn)")):
            with self.assertRaises(NoData) as e:
                q_queue_mw.read_question(q)
            self.assertIn(words, str(e.exception), q)


if __name__ == "__main__":
    unittest.main()
