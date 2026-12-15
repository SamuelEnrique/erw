"""Chain 910 (session 23044): what the sixth thirty's first asking found in answers that existed before it
(warehouse/analysis/research/thirty_f_c910.json, asked at 23:20 UTC on 14 December 2026 with nothing built for it).

  hd02  "In how many hours of 2025 did CAISO curtail renewables while its grid was dirtier than 200 kg of CO2 per MWh?" was given
        every hour with curtailment: the condition on the grid's CO2 rate was dropped. Refused by name now (q_caiso_curtailment_hours)
  hb02  "By how much did the average day-ahead price at ERCOT's North hub change from 2024 to 2025?" was refused as naming more than
        one year. With a word of change, "from 2024 to 2025" is one year set against another (engine.sides_named, YEAR_SIDES answers)
  hc03  "What did commercial customers pay per kWh in Texas compared with California in 2025?" reached no answer: the retail answer
        needed the word electricity or power. A price per kWh paid by a class of customer is its own
  hd04  "How much money did grid-storage startups raise in 2025?" and
  hd06  "How much solar was curtailed in ERCOT last year?" named nothing: each is refused before any answer with what is not held
  ha05  "... among projects finished since 2021" was refused by the engine as a span; the waits-by-place answer reads it when it is
        the card's own five years, and refuses another span by name

No table is read: every check is the pick, the split into sides, or the answer's own reading of the question.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402      (pick and sides_named call no model and read no table)
import q_caiso_curtailment_hours as hours  # noqa: E402
import q_ercot_hub_price as ercot_hub  # noqa: E402
import q_interconnection_time_states as places  # noqa: E402
import q_retail_power as retail  # noqa: E402
from research_common import NoData  # noqa: E402

HD02 = "In how many hours of 2025 did CAISO curtail renewables while its grid was dirtier than 200 kg of CO2 per MWh?"
HB02 = "By how much did the average day-ahead price at ERCOT's North hub change from 2024 to 2025?"
HC03 = "What did commercial customers pay per kWh in Texas compared with California in 2025?"
HA05 = "Which Texas counties saw solar projects reach operation fastest after their interconnection request, among projects finished since 2021?"


def name(question):
    m, _ = engine.pick(question)
    return m.NAME if m is not None else None


class TheHoursOfCurtailmentBesideACo2Rate(unittest.TestCase):
    def test_a_condition_on_the_grids_rate_is_refused_by_name(self):
        for question in (HD02,
                         "In how many hours of 2025 was CAISO curtailing solar while its carbon intensity was above 250?",
                         "How many hours of 2025 did CAISO curtail wind when the grid was at its cleanest?"):
            with self.assertRaises(NoData) as e:
                hours.read_question(question)
            self.assertIn("reads no CO2 rate", str(e.exception), question)
            self.assertIn("Held:", str(e.exception), question)

    def test_the_count_alone_is_read_as_before(self):
        fuels, thr, period = hours.read_question(hours.EXAMPLE)
        self.assertEqual((fuels, thr, period), (["solar"], None, ("year", 2025)))
        fuels, thr, period = hours.read_question("In how many hours of 2025 did CAISO curtail more than 1,000 MWh of wind and solar?")
        self.assertEqual((fuels, thr["mwh"], period), (["solar", "wind"], 1000.0, ("year", 2025)))


class OneYearToAnother(unittest.TestCase):
    def test_a_change_from_one_year_to_another_is_two_sides(self):
        self.assertEqual(name(HB02), "ercot_hub_price")
        self.assertEqual(engine.sides_named(HB02, ercot_hub),
                         [("2024", "By how much did the average day-ahead price at ERCOT's North hub change in 2024?"),
                          ("2025", "By how much did the average day-ahead price at ERCOT's North hub change in 2025?")])
        q = "How much did the average real-time price at ERCOT's West hub rise between 2023 and 2025?"
        self.assertEqual([s for s, _ in engine.sides_named(q, ercot_hub)], ["2023", "2025"])

    def test_a_span_of_years_with_no_word_of_change_is_not_split(self):
        for q in ("What was the average day-ahead price at ERCOT's North hub from 2024 to 2025?",
                  "In how many hours was the real-time price at ERCOT's West hub above USD 100 per MWh between 2023 and 2025?",
                  "By how much did the average day-ahead price at ERCOT's North hub change from 2025 to 2025?"):
            self.assertIsNone(engine.sides_named(q, ercot_hub), q)

    def test_the_older_year_forms_are_read_as_before(self):
        q = "What was the average day-ahead price at ERCOT's North hub in 2025, against 2024?"
        self.assertEqual([s for s, _ in engine.sides_named(q, ercot_hub)], ["2025", "2024"])

    def test_an_answer_that_reads_no_year_sides_is_not_split(self):
        self.assertIsNone(engine.sides_named("By how much did what commercial customers paid for electricity in Texas change from 2024 to 2025?", retail)
                          if not getattr(retail, "YEAR_SIDES", False) else None)


class APricePerKwh(unittest.TestCase):
    def test_a_class_of_customer_and_a_price_per_kwh_go_to_the_retail_answer(self):
        self.assertEqual(name(HC03), "retail_power")
        self.assertEqual([s for s, _ in engine.sides_named(HC03, retail)], ["Texas", "California"])
        self.assertEqual(name("What did industrial customers pay per kWh in Ohio in 2025?"), "retail_power")

    def test_the_older_wordings_and_the_neighbours_keep_their_answers(self):
        self.assertEqual(name("What did residential customers pay for electricity in Texas in 2025?"), "retail_power")
        self.assertNotEqual(name("What did a 4-hour battery earn per kWh of capacity in ERCOT?"), "retail_power")
        self.assertNotEqual(name("What was the wholesale price per kWh at ERCOT's North hub in 2025?"), "retail_power")


class TwoFiguresNoTableHolds(unittest.TestCase):
    def test_a_startups_raise_and_ercots_curtailment_are_refused_before_any_answer(self):
        for question, said in (
                ("How much money did grid-storage startups raise in 2025?", "trackers of deals and data center projects"),
                ("How much venture capital went into long-duration storage in 2025?", "trackers of deals and data center projects"),
                ("How much solar was curtailed in ERCOT last year?", "no curtailment figure is held for ERCOT"),
                ("How much wind did ERCOT curtail in 2025?", "no curtailment figure is held for ERCOT"),
                ("What was ERCOT's wind curtailment in 2025, in MWh?", "no curtailment figure is held for ERCOT"),
                ("Did CAISO curtail more solar than Texas in 2025?", "no curtailment figure is held for ERCOT")):
            m, why = engine.pick(question)
            self.assertIsNone(m, question)
            self.assertEqual(why[0], "none", question)
            self.assertTrue(any(said in reason for reason in why[1]), (question, why))

    def test_the_patterns_take_no_question_an_answer_holds(self):
        for question, answer in (
                ("How much wind and solar did CAISO curtail in 2025, in MWh?", "curtailment_year"),
                ("How much wind and solar did the Southwest Power Pool curtail in each month of 2025?", "curtailment_year"),
                ("What was the average day-ahead price at ERCOT's West hub in 2025?", "ercot_hub_price"),
                ("How many MW of battery storage were operating in Texas?", "battery_capacity")):
            self.assertEqual(name(question), answer, question)
        for question in ("In the hours CAISO curtailed solar in 2025, what did a flat 100 MW load pay in ERCOT?",
                         "What did a flat 300 MW load pay for day-ahead energy in ERCOT against CAISO in 2025?",
                         "How much did Tesla raise its prices in 2025?"):
            _, why = engine.pick(question)
            for _rx, reason in engine.ep.NOT_HELD_RE:
                self.assertNotIn(reason, why[1], question)


class SinceTheFirstOfTheFiveYears(unittest.TestCase):
    def test_since_a_year_reaches_the_answer_and_is_read_as_a_span_to_the_files_last_year(self):
        self.assertEqual(name(HA05), "interconnection_time_states")
        self.assertEqual(places.read_question(HA05)["year"], (2021, None))

    def test_another_span_is_refused_by_name(self):
        for question, said in (
                ("In which states did solar projects take longest from interconnection request to operation over the last three years?", "the last three years"),
                ("In which states did solar projects take longest from interconnection request to operation since June 2023?", "from a month"),
                ("In which states did solar projects take longest from interconnection request to operation since the end of 2022?", "a year's end")):
            with self.assertRaises(NoData) as e:
                places.read_question(question)
            self.assertIn(said, str(e.exception), question)

    def test_the_five_years_and_one_year_are_read_as_before(self):
        self.assertIsNone(places.read_question("In which states did solar projects take longest from interconnection request to operation over the last five years?")["year"])
        self.assertEqual(places.read_question("In which states did solar projects take longest from interconnection request to operation in 2024?")["year"], 2024)
        self.assertEqual(places.read_question("In which states did solar projects take longest from interconnection request to operation in 2021 to 2025?")["year"],
                         (2021, 2025))


if __name__ == "__main__":
    unittest.main()
