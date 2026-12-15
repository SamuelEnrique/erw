"""Chain 910 (session 23015): the Research answer queue_fuel_shares, written for the thirty's i03 ("What share of the MW
in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?"), refused until now.

Pinned here: the pick for three wordings of i03 and that its neighbours keep their own answers; the shares on MADE-UP
queue tables (invented projects; the figures below are worked by hand in the comments); the hybrid counted under each
fuel it names with its whole MW, said in the first sentence; the share of the projects when the projects are asked; the
refusals (a fuel not read, a group of fuels, what left a queue, a year); the Python file reprinting every number; and the
mend this answer's near neighbours called for in queue_outcomes ("what share of the MW withdrawn ... was solar").

No model: RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_queue_fuel_shares as mod  # noqa: E402
import q_queue_outcomes as outcomes  # noqa: E402
from research_common import NoData  # noqa: E402

HEAD = "entity_id,name,capacity_mw,status,queue_id,fuel_technology,queue_date,vintage,retrieved_at"
# MADE UP. ERCOT: five active projects, 1,000 MW, no hybrid; one withdrawn project that must not be counted
#   battery 2 projects 300 MW (30.0% of the MW, 40.0% of the projects); solar 1 project 200 MW (20.0%, 20.0%);
#   gas 1 project 400 MW (40.0%, 20.0%); wind 1 project 100 MW
ERCOT = ["e:1,A,100,active,1,Other - Battery Energy Storage,2023-01-01,2032-01-05,2032-01-05T10:00:00Z",
         "e:2,B,200,active,2,Other - Battery Energy Storage,2023-02-01,2032-01-05,2032-01-05T10:00:00Z",
         "e:3,C,200,active,3,Solar - Photovoltaic Solar,2024-01-01,2032-01-05,2032-01-05T10:00:00Z",
         "e:4,D,400,active,4,Gas - Combined Cycle,2024-03-01,2032-01-05,2032-01-05T10:00:00Z",
         "e:5,E,100,active,5,Wind - Wind Turbine,2025-01-01,2032-01-05,2032-01-05T10:00:00Z",
         "e:6,F,900,withdrawn,6,Solar - Photovoltaic Solar,2020-01-01,2032-01-05,2032-01-05T10:00:00Z"]
# MADE UP. CAISO: four active projects, 800 MW, two of them hybrids
#   battery: c:1 (100, alone), c:2 (300, with solar), c:3 (200, with wind): 3 projects 600 MW (75.0% of the MW, 75.0% of the
#   projects), 2 hybrids, alone 100 MW (12.5%); solar: c:2 (300) and c:4 (200, alone): 2 projects 500 MW (62.5%, 50.0%),
#   1 hybrid, alone 200 MW (25.0%). The two shares sum to 137.5%: c:2 is in both
CAISO = ["c:1,A,100,active,1,Storage,2023-01-01,2032-01-06,2032-01-06T10:00:00Z",
         "c:2,B,300,active,2,Photovoltaic + Storage,2023-02-01,2032-01-06,2032-01-06T10:00:00Z",
         "c:3,C,200,active,3,Wind Turbine + Storage,2024-01-01,2032-01-06,2032-01-06T10:00:00Z",
         "c:4,D,200,active,4,Photovoltaic,2024-03-01,2032-01-06,2032-01-06T10:00:00Z"]
I03 = "What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?"


def tables(folder):
    for name, rows in (("ercot_interconnection_queue", ERCOT), ("caiso_interconnection_queue", CAISO)):
        with open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20320106T100000Z (UTC) by a test fixture\n" + HEAD + "\n" + "\n".join(rows) + "\n")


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
            tables(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=checks, log=lambda *a: None)


class ThePick(General):
    def test_three_wordings_of_the_thirty_s_question(self):
        for q in (I03,
                  "What percent of the capacity active in the interconnection queues of ERCOT and CAISO is battery storage, solar and gas?",
                  "In ERCOT's interconnection queue and in CAISO's, what proportion of the MW is in battery storage projects, in solar projects and in gas projects?"):
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, "queue_fuel_shares", q)

    def test_the_neighbours_keep_their_own_answers(self):
        for q, name in (("How many MW of battery storage are active in ERCOT's interconnection queue?", "queue_mw"),
                        ("How many projects, and how many MW, are active in ERCOT's interconnection queue?", "queue_mw"),
                        ("Of the battery projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?", "queue_outcomes"),
                        ("Of the projects that entered ERCOT's interconnection queue in 2026, what share have withdrawn?", "queue_outcomes")):
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, name, q)

    def test_its_own_example_is_its_own(self):
        m, _ = engine.pick(mod.EXAMPLE)
        self.assertEqual(m.NAME, "queue_fuel_shares")


class TheShares(General):
    def test_two_queues_three_fuels_by_megawatts(self):
        card = self.ask(I03)
        self.assertEqual(card["id"], "queue_fuel_shares", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["ercot_all_projects"], n["ercot_all_mw"], n["ercot_all_hybrids"]), (5, 1000, 0))      # the withdrawn project is not counted
        self.assertEqual((n["ercot_battery_projects"], n["ercot_battery_mw"], n["ercot_battery_mw_share_pct"], n["ercot_battery_projects_share_pct"]), (2, 300, 30, 40))
        self.assertEqual((n["ercot_solar_mw_share_pct"], n["ercot_gas_mw_share_pct"]), (20, 40))
        self.assertEqual((n["caiso_all_projects"], n["caiso_all_mw"], n["caiso_all_hybrids"]), (4, 800, 2))
        self.assertEqual((n["caiso_battery_projects"], n["caiso_battery_mw"], n["caiso_battery_mw_share_pct"], n["caiso_battery_hybrids"]), (3, 600, 75, 2))
        self.assertEqual((n["caiso_battery_single_mw"], n["caiso_battery_single_mw_share_pct"]), (100, 12.5))
        self.assertEqual((n["caiso_solar_mw"], n["caiso_solar_mw_share_pct"], n["caiso_solar_single_mw_share_pct"]), (500, 62.5, 25))
        self.assertNotIn("caiso_gas_mw", n)                                       # CAISO's made-up queue lists no gas project
        s = card["subtitle"]
        self.assertTrue(s.startswith("Of the 1.0 GW active in ERCOT's interconnection queue (its report read on 2032-01-05), projects that name battery storage "
                                     "hold 30.0% (0.3 GW), solar 20.0% (0.2 GW) and gas 40.0% (0.4 GW); of the 0.8 GW active in CAISO's"), s)
        self.assertIn("battery storage hold 75.0% (0.6 GW) and solar 62.5% (0.5 GW); it lists no active gas project", s)
        # the overlap is in the first sentence, for the queue that has it and not for the one that has none
        self.assertIn("(in CAISO's, 2 of 4 projects name two technologies and each is counted with its whole MW under every fuel it names)", s)
        self.assertNotIn("in ERCOT's, ", s)
        self.assertIn("none of them names more than one technology, so the fuels' shares do not overlap", card["why"])
        self.assertIn("the projects that name battery storage alone hold 100 MW, 12.5% of the queue's MW", card["why"])
        self.assertIn("each operator's own report, of different days: they are set beside each other, not added", card["why"])
        self.assertIn("ERCOT and CAISO", card["answers"])
        self.assertNotIn(chr(0x2014), s + card["why"] + card["answers"])

    def test_the_python_file_reprints_every_number(self):
        card = self.ask(I03)
        rep = card["reproduced"]
        self.assertTrue(rep["python_all_matched"], [x for x in rep["python"] if not x["matched"]])
        self.assertEqual({x["key"] for x in rep["python"]}, set(card["numbers"]))
        self.assertIn("collapse (sum) mw projects hybrid, by(grid counted_as)", card["do_file"])

    def test_the_projects_lead_when_the_projects_are_asked(self):
        card = self.ask("What share of the projects in CAISO's interconnection queue are battery storage?")
        self.assertEqual(card["id"], "queue_fuel_shares", card.get("refusal"))
        self.assertTrue(card["subtitle"].startswith("Of the 4 projects active in CAISO's interconnection queue (its report read on 2032-01-06), those that name "
                                                    "battery storage are 75.0% (3)"), card["subtitle"])
        self.assertNotIn("whole MW", card["subtitle"])       # a count of projects does not carry a hybrid's MW twice

    def test_no_fuel_named_is_all_five_and_a_fuel_with_no_project_is_said(self):
        card = self.ask("What share of the MW active in ERCOT's interconnection queue does each fuel hold?")
        self.assertEqual(card["id"], "queue_fuel_shares", card.get("refusal"))
        self.assertEqual(card["numbers"]["ercot_wind_mw_share_pct"], 10)
        self.assertIn("it lists no active nuclear project", card["subtitle"])


class TheRefusals(General):
    def test_what_the_answer_does_not_read_is_refused_by_name(self):
        for q, words in (("What share of the MW in ERCOT's interconnection queue is offshore wind?", "the question names offshore"),
                         ("What share of the MW in ERCOT's interconnection queue is renewable?", "a group of fuels"),
                         ("What share of the MW active in ERCOT's and CAISO's and the Southwest Power Pool's and the Southeast's interconnection queues is solar?",
                          "more than three")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn(words, str(e.exception), q)

    def test_a_year_and_a_forecast_get_no_share(self):
        for q in ("What share of the MW in ERCOT's interconnection queue was battery storage in 2023?",
                  "What share of the MW in ERCOT's interconnection queue will be built?",
                  "What share of the MW in PJM's interconnection queue is battery storage?"):
            self.assertEqual(self.ask(q, checks=False)["id"], "research_refusal", q)

    def test_the_queue_card_reads_this_answer_s_own_words_back(self):
        for g in mod.GRID_ASK:
            for f in [None] + list(mod.FUEL_ASK):
                text = f"{mod.FUEL_ASK[f] + ' ' if f else ''}projects active in the {mod.GRID_ASK[g]} interconnection queue"
                self.assertEqual(mod.queue.read_question(text), (g, f, "active"), text)


class TheFuelOfWhatLeft(General):
    """The near neighbour that caught queue_outcomes: of what withdrew, the part that is solar, is not, of the solar projects
    that left, the share that withdrew."""

    def test_the_fuel_as_what_the_share_is_is_refused(self):
        for q in ("What share of the MW withdrawn from CAISO's interconnection queue was solar?",
                  "Of the projects that have left ERCOT's interconnection queue, what share were battery storage?"):
            with self.assertRaises(NoData) as e:
                outcomes.read_question(q)
            self.assertIn("not one fuel's part of what left", str(e.exception), q)

    def test_the_fuel_as_whose_share_it_is_is_still_read(self):
        self.assertEqual(outcomes.read_question("Of the battery projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?"),
                         ("ERCOT", "battery", None))
        self.assertEqual(outcomes.read_question("Of the solar projects that have left CAISO's interconnection queue, what share reached operation and what share withdrew?"),
                         ("CAISO", "solar", None))
        self.assertEqual(outcomes.read_question("What share of the battery projects that have left ERCOT's interconnection queue reached operation?"),
                         ("ERCOT", "battery", None))


if __name__ == "__main__":
    unittest.main()
