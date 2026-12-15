"""Chain 910 (session 23097): two grids joined by "or" set one against the other (the eleventh thirty's ma06 and md06, held but refused for
naming two grids).

md06, "Which curtailed more wind in 2025, SPP or CAISO, and by how many MWh?": engine._sides_or reads "A or B" (two or three sides of the
answer's own SIDES, next to each other, joined by "or" and small words) as sides, when the question asks which or holds a comparative.
ma06, "Did battery projects that reached operation in 2025 wait longer to connect in CAISO or in ERCOT?": the grids answer of
interconnection time takes two grids joined by "or" as its comparison words, and its first sentence says which median was the longer.

Pinned on MADE-UP tables written here (the ones of tests 23013 and 23078): SPP wind 800 MWh a month in 2025 and 900 in 2024, CAISO wind
100 a month; solar projects that reached operation in 2029, medians 30 months in ERCOT and 85 in CAISO. No warehouse table, no network,
no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
import test_session23013_research_interconnection_time_grids as grids_test  # noqa: E402
import test_session23078_research_curtailment_years as years_test  # noqa: E402

MD06 = "Which curtailed more wind in 2025, SPP or CAISO, and by how many MWh?"
MA06_MADE_UP = "Did solar projects wait longer to connect in CAISO or in ERCOT?"      # no year: the five latest in the file, 2025 to 2029


def ask(question, write):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
        write(d)
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class TheSidesRead(unittest.TestCase):
    def setUp(self):
        import q_curtailment_year as cy
        self.groups = engine._side_groups(cy)

    def test_or_gives_the_sides(self):
        for q, want in ((MD06, ["SPP", "CAISO"]),
                        ("Did SPP or CAISO curtail more wind in 2025?", ["SPP", "CAISO"]),
                        ("Which grid curtailed less solar in 2024, CAISO or the Southwest Power Pool?", ["CAISO", "Southwest Power Pool"])):
            got = engine._sides_or(q, self.groups)
            self.assertEqual([s for s, _ in got or []], want, q)
        self.assertEqual(engine._sides_or(MD06, self.groups)[0][1], "Which curtailed more wind in 2025, SPP, and by how many MWh?")

    def test_not_without_which_or_a_comparative_and_not_apart(self):
        for q in ("How much wind did SPP or CAISO curtail in 2025?",      # no which, no comparative: not a comparison
                  "Which curtailed more wind, SPP in 2025 or CAISO?",      # something of its own between the sides
                  "Which curtailed more wind in 2025, SPP against CAISO?",      # read by the older reading, not this one
                  "Which curtailed more wind in 2025, SPP or SPP?"):
            self.assertIsNone(engine._sides_or(q, self.groups), q)


class TheCards(unittest.TestCase):
    def test_md06_is_answered_side_by_side_with_the_difference(self):
        card = ask(MD06, years_test.write_table)
        self.assertEqual(card["id"], "curtailment_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertIn("the Southwest Power Pool curtailed 9,600 MWh of wind", card["subtitle"])
        self.assertIn("CAISO curtailed 1,200 MWh of wind", card["subtitle"])
        self.assertTrue(card["subtitle"].endswith("the larger less the smaller: 8,400 MWh (SPP the larger)"), card["subtitle"])

    def test_ma06_goes_to_the_grids_answer_and_says_which_was_longer(self):
        self.assertEqual(engine.pick(MA06_MADE_UP)[0].NAME, "interconnection_time_grids")
        card = ask(MA06_MADE_UP, grids_test.table)
        self.assertEqual(card["id"], "interconnection_time_grids", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertTrue(card["subtitle"].endswith("; the median in CAISO was 55.0 months longer than in ERCOT"), card["subtitle"])

    def test_one_grid_with_longer_stays_with_the_one_grid_answer(self):
        self.assertEqual(engine.pick("Did solar projects in ERCOT wait longer to connect in 2025?")[0].NAME, "interconnection_time")
        self.assertEqual(engine.pick("Did battery projects that reached operation in 2025 wait longer to connect in ERCOT?")[0].NAME,
                         "interconnection_time")


if __name__ == "__main__":
    unittest.main()
