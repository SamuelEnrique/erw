"""Chain 910 (session 23022): the Research answer battery_counties, written for the second thirty's d08 ("Which county in
Texas has the most battery storage operating?") and the fifth twenty's e20 (a county named), which the battery card had
given the state's total and then left.

The table is MADE UP in a temporary folder (invented generators):
  Texas: Alpha County 300 MW in two generators (100 and 200); Beta 300 MW in one; Gamma 50 MW in one; one of 25 MW with no county
  California: Delta 70 MW in one
so Texas holds 675 MW in 5 generators and 3 counties; Alpha and Beta tie at 300 MW and Alpha is first by its name.

Pinned: the pick for three wordings and that the neighbours keep their own answers; the ranking and the tie; one county
named, with its rank and share; the generator with no county; the refusals; the Python file reprinting every number.
RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_counties as mod  # noqa: E402
from research_common import NoData  # noqa: E402

ROWS = [("A1", "TX", "Alpha", 100), ("A2", "TX", "Alpha", 200), ("B1", "TX", "Beta", 300), ("G1", "TX", "Gamma", 50), ("N1", "TX", "", 25),
        ("D1", "CA", "Delta", 70)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,county,balancing_authority,technology,nameplate_mw,net_summer_mw,energy_capacity_mwh,operating_year,vintage,retrieved_at\n")
        for name, state, county, mw in ROWS:
            f.write(f"eia860m:{name},{name},{state},{county},ERCO,Batteries,{mw},{mw},{mw * 2},2024,2026-10,2026-12-05T00:00:00Z\n")
        f.write("eia860m:S1,S1,TX,Alpha,ERCO,Solar Photovoltaic,900,900,,2020,2026-10,2026-12-05T00:00:00Z\n")      # not a battery: never counted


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
    def test_three_wordings_and_a_county_named(self):
        for q in ("Which county in Texas has the most battery storage operating?",
                  "Which Texas counties have the most battery storage operating?",
                  "In which counties of Texas is the most battery storage operating in the latest month EIA-860M lists?",
                  "How many MW of battery storage were operating in Harris County, Texas, in the latest month?",
                  mod.EXAMPLE):
            self.assertEqual(self.name(q), "battery_counties", q)

    def test_the_neighbours_keep_their_own_answers_or_none(self):
        self.assertEqual(self.name("How many MW of battery storage were operating in Texas in the latest month?"), "battery_capacity")
        self.assertEqual(self.name("Which states have the most battery storage operating?"), "battery_states")
        # chain 910 (session 23072): "Which county in Texas added the most battery storage in 2025?" is now this answer's, read as the
        # batteries of EIA-860M's latest month whose operating year is 2025 (test_session23072); it was pinned here as not taken
        for q in ("Which county in Texas has the least battery storage operating?",
                  "Which county in Texas has the most battery storage planned?", "How many counties in Texas have battery storage operating?",
                  "Which county in Texas has the most battery storage operating per capita?", "Which county in Texas has the most solar generators operating?"):
            self.assertNotEqual(self.name(q), "battery_counties", q)


class TheRanking(General):
    def test_the_counties_of_a_state_largest_first_a_tie_by_name(self):
        card = self.ask("Which county in Texas has the most battery storage operating?")
        self.assertEqual(card["id"], "battery_counties", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["state_mw"], n["state_generators"], n["counties"], n["no_county_generators"]), (675, 5, 3, 1))
        self.assertEqual([(n[f"top_{i}_county"], n[f"top_{i}_mw"], n[f"top_{i}_generators"]) for i in (1, 2, 3)],
                         [("Alpha", 300, 2), ("Beta", 300, 1), ("Gamma", 50, 1)])
        self.assertNotIn("top_4_county", n)
        self.assertEqual(card["subtitle"], "In October 2026, the most battery storage operating in Texas was in Alpha County, 300 MW in 2 battery generators "
                                           "EIA-860M lists; then Beta (300 MW), Gamma (50 MW); the state's 675 MW stand in 3 counties")
        self.assertIn("1 of them carry no county and are in the state's total and in no county", card["why"])
        self.assertIn("not where their power is used", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"], [x for x in card["reproduced"]["python"] if not x["matched"]])
        self.assertNotIn("Delta", card["csv_text"])                       # another state's rows are never read
        self.assertNotIn("Solar Photovoltaic", card["csv_text"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_one_county_named_with_its_rank_and_share(self):
        card = self.ask("How many MW of battery storage were operating in Gamma County, Texas, in the latest month?")
        n = card["numbers"]
        self.assertEqual((n["county_mw"], n["county_generators"], n["county_rank"]), (50, 1, 3))
        self.assertAlmostEqual(n["county_share_pct"], 50 / 675 * 100, places=5)
        self.assertEqual(card["subtitle"], "In October 2026, 50 MW of battery storage was operating in Gamma County, Texas (1 battery generator EIA-860M lists), "
                                           "7.4% of the state's 675 MW; it is 3rd of the state's 3 counties with a battery")
        self.assertTrue(card["reproduced"]["python_all_matched"], [x for x in card["reproduced"]["python"] if not x["matched"]])
        self.assertIn("county_rank", {x["key"] for x in card["reproduced"]["python"]})


class TheRefusals(General):
    def test_no_state_a_county_not_listed_and_a_year(self):
        with tempfile.TemporaryDirectory() as d:
            table(d)
            for q, words in (("Which county in the United States has the most battery storage operating?", "no state, or more than one"),
                             ("How many MW of battery storage were operating in Omega County, Texas?", "lists no operating battery in a county"),
                             ("Which county in Texas had the most battery storage operating in 2023?", "latest month only"),
                             ("Which county in Wyoming has the most battery storage operating?", "no operating batteries are listed for Wyoming")):
                with self.assertRaises(NoData) as e:
                    mod.compute(d, question=q)
                self.assertIn(words, str(e.exception), q)

    def test_the_ordinals(self):
        self.assertEqual([mod.ordinal(k) for k in (1, 2, 3, 4, 11, 12, 13, 21, 22, 26, 101, 111)],
                         ["1st", "2nd", "3rd", "4th", "11th", "12th", "13th", "21st", "22nd", "26th", "101st", "111th"])


if __name__ == "__main__":
    unittest.main()
