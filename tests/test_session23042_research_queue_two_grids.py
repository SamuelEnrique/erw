"""Chain 910 (session 23042): the fifth thirty's gd03, "How many MW of nuclear projects are in the interconnection queues of
ERCOT and the Southwest Power Pool?", was refused with "names no grid this answer reads ..., or more than one": the reader was
not told which, or why two queues are not put together.

The refusal now names the grids and the reason session 23014 gave for not setting them side by side: each grid's queue is read
from a different report of a different day. No table is read here: the refusal comes from the answer's own reading of the
question. One grid is read as before, and a question with no grid keeps its own sentence.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402      (pick and sides_named call no model and read no table)
import q_queue_mw as queue  # noqa: E402
from research_common import NoData  # noqa: E402

GD03 = "How many MW of nuclear projects are in the interconnection queues of ERCOT and the Southwest Power Pool?"


class TwoGridsNamed(unittest.TestCase):
    def test_two_grids_are_refused_naming_both_and_the_reason(self):
        for question, names in ((GD03, ("ERCOT", "the Southwest Power Pool")),
                                ("How many MW of gas projects are in the interconnection queues of ERCOT and CAISO?", ("ERCOT", "CAISO")),
                                ("How many MW of nuclear projects are active in ERCOT's interconnection queue, against the Southwest Power Pool's?",
                                 ("ERCOT", "the Southwest Power Pool"))):
            with self.assertRaises(NoData) as e:
                queue.read_question(question)
            said = str(e.exception)
            self.assertIn("more than one grid", said, question)
            for name in names:
                self.assertIn(name, said, question)
            self.assertIn("a different report of a different day", said, question)
            self.assertIn("one grid at a time", said, question)
            self.assertNotIn("no grid", said, question)

    def test_the_question_still_goes_to_the_queue_answer_and_is_not_split_by_grid(self):
        mod, _why = engine.pick(GD03)
        self.assertEqual(mod.NAME, "queue_mw")
        self.assertIsNone(engine.sides_named(GD03, queue))      # the grids are not this answer's sides (session 23014)

    def test_no_grid_keeps_its_own_sentence(self):
        with self.assertRaises(NoData) as e:
            queue.read_question("How many MW of nuclear projects are active in the interconnection queue?")
        self.assertIn("names no grid this answer reads", str(e.exception))
        self.assertNotIn("more than one", str(e.exception))

    def test_one_grid_is_read_as_before(self):
        self.assertEqual(queue.read_question("How many MW of nuclear projects are active in ERCOT's interconnection queue?"), ("ERCOT", "nuclear", "active"))
        self.assertEqual(queue.read_question("How many MW of solar projects have withdrawn from the Southwest Power Pool's interconnection queue?"),
                         ("SPP", "solar", "withdrawn"))


if __name__ == "__main__":
    unittest.main()
