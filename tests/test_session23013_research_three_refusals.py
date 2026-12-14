"""Chain 910 (session 23013): three faults in answers that existed before this chain, found while "side by side" was built
(docs/state/c910/modules/sides/single_answer_faults_seen.txt) and mended as refusals that name what was asked.

  queue_mw      "What share of the MW in ERCOT's interconnection queue is battery storage?" was given projects and MW
  retail_power  "last year" and "over the past year" were given the latest month alone
  retail_power  "West Texas in 2025" was read as Texas in 2025

No table is read: each refusal comes from the answer's own reading of the question. The questions the answers took
before are still read as before.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import q_queue_mw as queue  # noqa: E402
import q_retail_power as retail  # noqa: E402
from research_common import NoData  # noqa: E402


class AShareOfAQueue(unittest.TestCase):
    def test_a_share_a_percent_and_a_proportion_are_refused_by_name(self):
        for question, word in (("What share of the MW in ERCOT's interconnection queue is battery storage?", "share"),
                               ("What percent of the projects in CAISO's interconnection queue are solar?", "percent"),
                               ("What proportion of ERCOT's interconnection queue is gas?", "proportion")):
            with self.assertRaises(NoData) as e:
                queue.read_question(question)
            self.assertIn(f"asks for a {word}", str(e.exception), question)
            self.assertIn("does not divide", str(e.exception), question)

    def test_the_megawatts_of_one_fuel_are_still_read(self):
        self.assertEqual(queue.read_question("How many MW of battery storage are active in ERCOT's interconnection queue?")[2], "active")
        self.assertEqual(queue.read_question("How many MW of solar projects have withdrawn from CAISO's interconnection queue?")[2], "withdrawn")


class AYearNotNamed(unittest.TestCase):
    def test_last_year_the_past_year_and_this_year_are_refused_by_name(self):
        for question in ("What did industrial customers pay per kWh for electricity in Texas last year?",
                         "What did residential customers pay per kWh in California over the past year?",
                         "What have commercial customers paid per kWh in Arizona so far this year?"):
            with self.assertRaises(NoData) as e:
                retail.read_question(question)
            self.assertIn("without naming the year", str(e.exception), question)

    def test_a_year_named_and_no_period_at_all_are_still_read(self):
        self.assertEqual(retail.read_question("What did industrial customers pay per kWh for electricity in Texas in 2025?")[2], "2025")
        self.assertIsNone(retail.read_question("What do residential customers pay per kWh for electricity in Texas?")[2])
        # "a year before" beside a year named is the answer's own comparison, not a year left unnamed
        self.assertEqual(retail.read_question("What did residential customers pay per kWh in Texas in 2025, against the year before?")[2], "2025")


class APartOfAState(unittest.TestCase):
    def test_west_texas_and_southern_california_are_refused(self):
        for question, part in (("What did residential customers pay per kWh for electricity in West Texas in 2025?", "west texas"),
                               ("What did commercial customers pay per kWh in Southern California in 2025?", "southern california"),
                               ("What did industrial customers pay per kWh in upstate New York in 2025?", "upstate new york")):
            with self.assertRaises(NoData) as e:
                retail.read_question(question)
            self.assertIn(part, str(e.exception), question)
            self.assertIn("a part of a state", str(e.exception), question)

    def test_states_whose_names_begin_with_a_direction_are_states(self):
        for question, code in (("What did residential customers pay per kWh in West Virginia in 2025?", "WV"),
                               ("What did residential customers pay per kWh in North Dakota in 2025?", "ND"),
                               ("What did residential customers pay per kWh in South Carolina in 2025?", "SC"),
                               ("What did residential customers pay per kWh in Texas in 2025?", "TX")):
            self.assertEqual(retail.read_question(question)[0], code, question)


if __name__ == "__main__":
    unittest.main()
