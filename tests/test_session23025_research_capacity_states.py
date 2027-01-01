"""Chain 910 (session 23025): the Research answer capacity_states, written for the third thirty's x07 ("Which three states
have the most solar generating capacity operating?"), which the generator card had given the country's total.

The table is MADE UP in a temporary folder (invented generators):
  solar: Texas 300 MW in two generators (100 and 200), California 300 MW in one, Florida 50 MW in one, Arizona 25 MW in one
  wind:  Iowa 500 MW in one
so the country's solar is 675 MW in 5 generators and 4 states; California and Texas tie at 300 MW and California is first
by its code (CA before TX); the three largest hold 650 of 675 MW, 96 percent.

Pinned: the pick for three wordings and that the neighbours keep their own answers; the ranking, the tie and the count
of states asked; the refusals; the Python file reprinting every number; and the two faults the answer's own probe
questions found ("which twenty states" given five; "which state generated the most" given the country's total by the
generation mix answer). RESEARCH_GENERAL is set to off for each test and put back after.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

# Session 49400 (chain 1015): a year to come by the clock, as engine.pick counts it (the test named 2027 and failed on a
# clean copy of main from 00:00 UTC on 1 January 2027).
NEXT_YEAR = dt.datetime.now(dt.timezone.utc).year + 1

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_capacity_states as mod  # noqa: E402
from research_common import NoData  # noqa: E402

ROWS = [("T1", "TX", "Solar Photovoltaic", 100), ("T2", "TX", "Solar Photovoltaic", 200), ("C1", "CA", "Solar Photovoltaic", 300),
        ("F1", "FL", "Solar Photovoltaic", 50), ("A1", "AZ", "Solar Photovoltaic", 25), ("W1", "IA", "Onshore Wind Turbine", 500)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,technology,nameplate_mw,net_summer_mw,operating_year,vintage,retrieved_at\n")
        for name, state, tech, mw in ROWS:
            f.write(f"eia860m:{name},{name},{state},Alpha,{tech},{mw},{mw},2020,2026-10,2026-12-05T00:00:00Z\n")


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, checks=True):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=checks, log=lambda *a: None)

    def name(self, question):
        m, _ = engine.pick(question)
        return m.NAME if m is not None else None


class ThePick(General):
    def test_three_wordings_and_its_example(self):
        for q in ("Which three states have the most solar generating capacity operating?", "Which states have the most solar capacity operating?",
                  "What are the top three states by solar generating capacity operating in the latest month?", mod.EXAMPLE):
            self.assertEqual(self.name(q), "capacity_states", q)

    def test_the_neighbours_keep_their_own_answers_or_none(self):
        self.assertEqual(self.name("Which states have the most battery storage operating?"), "battery_states")
        self.assertEqual(self.name("How many MW of solar generators were operating in Texas in the latest month EIA-860M lists?"), "capacity_by_technology")
        # session 23155: "added in 2025" is read now (test 23155); capacity planned for a year is not
        for q in (f"Which states plan to add the most solar capacity in {NEXT_YEAR}?", "Which states have the least coal capacity operating?",
                  "Which states have the most solar capacity planned?", "Which states have the most solar capacity per capita?",
                  "Which Texas counties have the most solar capacity operating?"):
            self.assertNotEqual(self.name(q), "capacity_states", q)

    def test_a_ranking_of_states_by_generation_is_not_given_the_country_s_total(self):
        self.assertNotEqual(self.name("Which state generated the most electricity from solar in 2025?"), "generation_mix")
        self.assertEqual(self.name("How much electricity did Texas generate from solar in 2025?"), "generation_mix")


class TheRanking(General):
    def test_three_states_largest_first_a_tie_by_code(self):
        card = self.ask("Which three states have the most solar generating capacity operating?")
        self.assertEqual(card["id"], "capacity_states", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["us_mw"], n["us_generators"], n["states"], n["top_n"]), (675, 5, 4, 3))
        self.assertEqual([(n[f"top_{i}_state"], n[f"top_{i}_mw"], n[f"top_{i}_generators"]) for i in (1, 2, 3)], [("CA", 300, 1), ("TX", 300, 2), ("FL", 50, 1)])
        self.assertNotIn("top_4_state", n)
        self.assertAlmostEqual(n["top_share_pct"], 650 / 675 * 100, places=5)
        self.assertEqual(card["subtitle"], "In October 2026, the most solar generating capacity (nameplate) operating was in California, 300 MW in 1 generator "
                                           "EIA-860M lists; then Texas (300 MW), Florida (50 MW); the country's 675 MW stand in 4 states and territories, 96% of "
                                           "it in these 3")
        self.assertNotIn("Wind", card["csv_text"])                        # another technology's rows are never read
        self.assertTrue(card["reproduced"]["python_all_matched"], [x for x in card["reproduced"]["python"] if not x["matched"]])
        self.assertEqual({x["key"] for x in card["reproduced"]["python"]} | {"month"}, set(n))
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_no_count_named_is_five(self):
        card = self.ask("Which states have the most solar capacity operating?")
        self.assertEqual(card["numbers"]["top_n"], 5)
        self.assertIn("Arizona (25 MW)", card["subtitle"])


class TheRefusals(General):
    def test_what_the_answer_does_not_read_is_refused_by_name(self):
        for q, words in (("Which twenty states have the most solar capacity operating?", "asks for twenty states"),
                         ("Which 15 states have the most solar capacity operating?", "asks for 15 states"),
                         ("Which states have the most solar and wind capacity operating?", "or more than one"),
                         ("Which states had the most solar capacity operating in 2020?", "latest month only")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(words, str(e.exception), q)

    def test_the_counts_it_reads(self):
        self.assertEqual(mod.read_question("Which two states have the most nuclear capacity operating?"), ("nuclear", 2))
        self.assertEqual(mod.read_question("Which 10 states have the most wind capacity?"), ("wind", 10))
        self.assertEqual(mod.read_question("Which states have the most coal capacity operating?"), ("coal", 5))


if __name__ == "__main__":
    unittest.main()
