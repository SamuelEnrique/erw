"""Chain 910 (session 23068): the eighth thirty's three wrong answers, mended. Two were new with the seventh thirty's mends.

jd05 "How much solar did CAISO curtail in the first quarter of 2025, against the first quarter of 2024?" was given the two whole years;
jb02 "In how many months of 2025 did a 2-hour battery in ERCOT earn less than USD 5,000 per MW?" was given the year's sum; ja07 "When
CAISO curtailed wind or solar in 2024, how clean was the grid in those hours compared with the rest of the year?" was given the year's
curtailment. Pinned: research_common.refuse_part_of_year; the refusals by name, read before any table; the pick of ja07 and the measure
it reads; and what stays as it was (a month named, the year to date, "clean energy"). No model is called and no table is read.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_year_revenue as by  # noqa: E402
import q_curtailment_days as cd  # noqa: E402
import q_curtailment_hours_price_co2 as ch  # noqa: E402
import q_curtailment_year as cy  # noqa: E402
import q_flat_load_spread as fs  # noqa: E402
import research_common as common  # noqa: E402
from research_common import NoData  # noqa: E402

JD05 = "How much solar did CAISO curtail in the first quarter of 2025, against the first quarter of 2024?"
JB02 = "In how many months of 2025 did a 2-hour battery in ERCOT earn less than USD 5,000 per MW?"
JA07 = "When CAISO curtailed wind or solar in 2024, how clean was the grid in those hours compared with the rest of the year?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return engine.pick(question)


class PartOfAYear(unittest.TestCase):
    def test_the_parts_named(self):
        for q in ("in the first quarter of 2025", "in Q3 2024", "in H1 2025", "in the second half of 2024", "over the summer of 2025",
                  "in the fall of 2024", "year to date", "so far in 2026", "in each quarter of 2025"):
            with self.assertRaises(NoData, msg=q):
                common.refuse_part_of_year(q)

    def test_a_year_a_month_and_other_words_are_not_parts(self):
        for q in ("in 2025", "in April 2025", "half of the curtailment", "how much did it fall from 2023 to 2025"):
            common.refuse_part_of_year(q)

    def test_each_whole_year_answer_refuses_a_part(self):
        for reader, q in ((cy.read_question, "How much solar did CAISO curtail in the first quarter of 2025?"),
                          (cd.read_question, "On how many days of the second half of 2024 did CAISO curtail more than 10,000 MWh of solar?"),
                          (by.read_question, "What did a 4-hour battery in ERCOT earn per MW in the summer of 2025?"),
                          (fs._year, "Which grid had the lowest average day-ahead price in the first half of 2025?")):
            with self.assertRaises(NoData) as e:
                reader(q)
            self.assertIn("part of a year", str(e.exception))

    def test_what_stays_read(self):
        self.assertIsNotNone(cy.read_question("How much solar did CAISO curtail in April 2025?"))
        self.assertIsNotNone(cd.read_question("On how many days so far this year did CAISO curtail more than 10,000 MWh of solar?"))


class TheThree(unittest.TestCase):
    def test_jd05_is_refused_by_name(self):
        mod, why = pick(JD05)
        self.assertEqual(getattr(mod, "NAME", None), "curtailment_year")
        with self.assertRaises(NoData) as e:
            cy.read_question("How much solar did CAISO curtail in the first quarter of 2025?")
        self.assertIn("first quarter", str(e.exception))

    def test_jb02_is_refused_by_name(self):
        self.assertEqual(getattr(pick(JB02)[0], "NAME", None), "battery_year_revenue")
        for q in (JB02, "In 2025, how many months did a 2-hour ERCOT battery earn above $8,000 per MW?"):
            with self.assertRaises(NoData) as e:
                by.read_question(q)
            self.assertIn("against an amount", str(e.exception))
        # a year set against another with "more than" is not an amount
        self.assertEqual(by.read_question("What did a 2-hour battery in ERCOT earn per MW in 2025?")[3], 2025)

    def test_ja07_goes_to_the_curtailment_hours_answer_and_reads_the_co2_rate(self):
        self.assertEqual(getattr(pick(JA07)[0], "NAME", None), "curtailment_hours_price_co2")
        self.assertIn("co2", ch.read_question(JA07)["asked"])

    def test_clean_energy_stays_with_the_year_answer(self):
        self.assertEqual(getattr(pick("How much clean energy did CAISO curtail in 2024?")[0], "NAME", None), "curtailment_year")


if __name__ == "__main__":
    unittest.main()
