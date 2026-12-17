"""Session 23093 (chain 910): a data center of a size named, asked in dollars or tons, that does not say when it draws its power, is read
as flat, the same MW in every hour, and the card says so in its first sentence with how to ask for another draw (the owner's ruling of
15 December 2026, replacing session 23090's refusal by name; the tenth thirty's lc02).

The figures are the flat load's own: asked of "a 200 MW data center" they equal those asked of "a flat 200 MW load". A data center said to
run flat, around the clock or only between two clock hours is read as it says, and its card carries no such sentence.

Pinned on test 23040's MADE-UP tables (every price and rate invented), written into a temporary folder. No real table, no network and no
model: RESEARCH_GENERAL is set to off for each test and put back after it.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import q_flat_load_dollars_tons as q  # noqa: E402
from test_session23040_research_flat_load_months_window import NAME, General  # noqa: E402

UNSAID = "What did a 200 MW data center pay for day-ahead energy in ERCOT in 2019?"
FLAT = "What did a flat 200 MW load pay for day-ahead energy in ERCOT in 2019?"
FIRST = ('The question does not say when the data center draws its power, so it is read as flat, the same 200 MW in every hour '
         '(for another draw, name its hours, as "only from 9 a.m. to 5 p.m."). A flat 200 MW load')


class ReadAsFlat(General):
    def test_the_first_sentence_says_it_and_the_figures_are_the_flat_load_s(self):
        card = self.ask(UNSAID)
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith(FIRST), card["subtitle"])
        self.assertIn("so the ERW reads it as flat", card["why"])
        self.assertIn("it is read as flat, the same MW in every hour", card["answers"] if "answers" in card else card.get("asks", ""))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        flat = self.ask(FLAT)
        self.assertEqual(flat["id"], NAME)
        for k in ("ercot_usd", "mwh", "hours"):
            self.assertEqual(card["numbers"][k], flat["numbers"][k], k)
        self.assertNotIn("does not say when", flat["subtitle"])

    def test_tons_and_two_grids_too(self):
        card = self.ask("Would a 300 MW data center have emitted fewer tons of CO2 in CAISO or in ERCOT in 2019 at the average rate, and what "
                        "would its power have cost in each?")
        self.assertEqual(card["id"], NAME, card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith(FIRST.replace("200", "300")), card["subtitle"])
        self.assertIn("ercot_t", card["numbers"])
        self.assertIn("caiso_usd", card["numbers"])

    def test_a_draw_said_is_read_as_said(self):
        for question in ("What did a 200 MW data center running around the clock pay for day-ahead energy in ERCOT in 2019?",
                         "What did a flat 200 MW data center pay for day-ahead energy in ERCOT in 2019?",
                         "What did a 200 MW data center that ran only from 9 a.m. to 5 p.m. pay for day-ahead energy in ERCOT in 2019?"):
            self.assertFalse(q.draw_unsaid(question), question)
            card = self.ask(question)
            self.assertEqual(card["id"], NAME, card.get("refusal"))
            self.assertNotIn("does not say when the data center draws", card["subtitle"], question)
        self.assertTrue(q.draw_unsaid(UNSAID))
        self.assertFalse(q.draw_unsaid(FLAT))      # a load, not a data center

    def test_a_connection_or_a_delivered_price_is_not_brought_here(self):
        for question in ("How long does a 300 MW data center wait for a grid connection in Texas?",
                         "What does a 100 MW data center pay for delivered power in Phoenix?"):
            self.assertNotEqual(self.picked(question), NAME, question)


if __name__ == "__main__":
    unittest.main()
