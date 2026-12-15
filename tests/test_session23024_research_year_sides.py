"""Chain 910 (session 23024): one year set against another. An answer that reads one year at a time says YEAR_SIDES = True,
and a question such as "in 2025, against 2024" is then asked once a year and given one card (engine.sides_named, after
the answer's own entity sides, which are tried first and are as before).

Pinned: the split of the question by year; that an entity card is never turned into a year card; that a later side cannot
bring a hub and a year of its own; the answers that do not say YEAR_SIDES; and one card on a MADE-UP table (invented
batteries: Texas, 100 and 50 MW began operating in 2025, 80 MW in 2024, 400 MW in 2019).

RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_capacity as battery  # noqa: E402
import q_ercot_hub_price as hub  # noqa: E402
import q_queue_mw as queue  # noqa: E402

ROWS = [("B1", "TX", 100, 2025), ("B2", "TX", 50, 2025), ("B3", "TX", 80, 2024), ("B4", "TX", 400, 2019)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,balancing_authority,technology,nameplate_mw,net_summer_mw,energy_capacity_mwh,operating_year,vintage,retrieved_at\n")
        for name, state, mw, year in ROWS:
            f.write(f"eia860m:{name},{name},{state},Alpha,ERCO,Batteries,{mw},{mw},{mw * 2},{year},2026-10,2026-12-05T00:00:00Z\n")


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old


class TheSplit(General):
    def test_one_year_against_another_is_asked_once_a_year(self):
        q = "What was the average day-ahead price at ERCOT's hub average in 2025, against 2024?"
        self.assertEqual(engine.sides_named(q, hub),
                         [("2025", "What was the average day-ahead price at ERCOT's hub average in 2025?"),
                          ("2024", "What was the average day-ahead price at ERCOT's hub average in 2024?")])
        three = engine.sides_named("How many MW of battery storage began operating in Texas in 2025, against 2024 and against 2023?", battery)
        self.assertEqual([lab for lab, _ in three], ["2025", "2024", "2023"])

    def test_the_answer_s_own_entities_come_first_and_are_as_before(self):
        q = "What was the average day-ahead price at ERCOT's West hub in 2025, against the North hub?"
        self.assertEqual([lab for lab, _ in engine.sides_named(q, hub)], ["West", "North"])

    def test_a_later_side_cannot_bring_a_hub_and_a_year_of_its_own(self):
        self.assertIsNone(engine.sides_named("What was the average day-ahead price at ERCOT's West hub in 2025, against the North hub in 2024?", hub))

    def test_two_years_with_no_comparison_word_are_not_sides(self):
        self.assertIsNone(engine.sides_named("What was the average day-ahead price at ERCOT's hub average in 2025 and 2024?", hub))

    def test_an_answer_that_does_not_say_so_is_not_asked_by_year(self):
        self.assertFalse(getattr(queue, "YEAR_SIDES", False))
        self.assertIsNone(engine.sides_named("How many MW of solar were active in ERCOT's interconnection queue in 2025, against 2024?", queue))

    def test_the_answers_that_say_so(self):
        said = sorted(m for m in engine.MODULES if getattr(engine.load(m), "YEAR_SIDES", False))
        self.assertEqual(said, ["q_battery_capacity", "q_battery_year_revenue", "q_capacity_by_technology", "q_curtailment_days", "q_curtailment_year",
                                "q_ercot_hub_price", "q_grid_co2_rate", "q_hub_price_year", "q_retail_power", "q_spp_hub_year"])      # session 23059 added the two curtailment
        # answers; session 23063 the battery's year; session 23083 the grid CO2 rate (year sides without entity sides)
        for m in said:      # a year side needs the one number the years are compared on
            self.assertTrue(hasattr(engine.load(m), "SIDE_NUMBER"), m)


class OneCardForTwoYears(General):
    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_batteries_that_began_operating_in_each_year(self):
        card = self.ask("How many MW of battery storage began operating in Texas in 2025, against 2024?")
        self.assertEqual(card["id"], "battery_capacity", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["y2025_nameplate_mw"], n["y2024_nameplate_mw"], n["sides_apart"]), (150, 80, 70))
        self.assertIn("the largest, 2025 (150 MW), less the smallest, 2024 (80 MW), is 70 MW", card["why"])
        self.assertIn("began operating in the year and was still operating in October 2026", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"], [x for x in card["reproduced"]["python"] if not x["matched"]])
        self.assertIn("y2025_nameplate_mw", {x["key"] for x in card["reproduced"]["python"]})

    def test_a_year_with_nothing_refuses_the_whole_by_name(self):
        card = self.ask("How many MW of battery storage began operating in Texas in 2025, against 2021?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("the side 2021 is not answered", card["refusal"])

    def test_one_year_alone_is_the_single_card(self):
        card = self.ask("How many MW of battery storage began operating in Texas in 2025?")
        self.assertEqual(card["numbers"]["nameplate_mw"], 150)
        self.assertNotIn("sides_apart", card["numbers"])


if __name__ == "__main__":
    unittest.main()
