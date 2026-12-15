"""Session 23090 (chain 910): a data center of a size named, asked in dollars or tons, that does not say when it draws its power, is refused
by name with the words that would bring it to the flat-load answer (the tenth thirty's lc02).

"Would a 300 MW data center have emitted fewer tons of CO2 in CAISO or in ERCOT in 2025 at the average rate, and what would its power have
cost in each?" was refused as a place the large-load answer does not cover, a reason that is not the question's. Session 23040 pinned that a
data center comes to the flat-load answer only when the question says it runs flat, around the clock or in a window of hours; that rule
stays. The question is now told what is missing. Only a question the flat-load answer could then take is told so: a delivered price, a place
it does not cover, or a connection or a wait goes on as before.

Session 23093 (the owner's ruling of 15 December 2026) replaces the refusal: such a question is answered by the flat-load answer, read as
flat, and its card says so in the first sentence (test_session23093). The first test below is changed to pin that pick; the other two are
as they were.

No table, no network and no model.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

LC02 = ("Would a 300 MW data center have emitted fewer tons of CO2 in CAISO or in ERCOT in 2025 at the average rate, and what would its power "
        "have cost in each?")


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class TheDrawUnsaid(unittest.TestCase):
    def test_answered_as_flat_since_session_23093(self):
        for q in (LC02, "What did a 200 MW data center pay for day-ahead energy in ERCOT in 2025?",
                  "How many tons of CO2 did a 200 MW data center carry in CAISO in 2025?"):
            self.assertEqual(pick(q)[0], "flat_load_dollars_tons", q)

    def test_said_it_is_the_flat_load_answer(self):
        for q in (LC02.replace("a 300 MW", "a flat 300 MW"),
                  "For a 200 MW data center running around the clock, which was cheaper for day-ahead energy in 2025, ERCOT or CAISO, and which carried less CO2?",
                  "How much would a 300 MW data center that ran only from 9 a.m. to 5 p.m. have paid in ERCOT in 2025?"):
            self.assertEqual(pick(q)[0], "flat_load_dollars_tons", q)

    def test_other_questions_are_not_given_this_reason(self):
        for q in ("What does a 100 MW data center pay for delivered power in Phoenix?",      # the sixth thirty's g07
                  "How long does a 300 MW data center wait for a grid connection in Texas?",
                  "How many MW of data center load are planned in Texas, and what will it cost?"):
            _, why = pick(q)
            what = why[1] if isinstance(why[1], (list, tuple)) else [why[1]]
            self.assertNotIn("does not say when the data center draws its power", " ".join(str(x) for x in what), q)


if __name__ == "__main__":
    unittest.main()
