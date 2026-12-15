"""Chain 910 (session 23017): what the third twenty of near neighbours taught five answers.

The third twenty (warehouse/analysis/research/twenty_c_c910.json) were written and committed before the engine was run on
any of them. Eleven were answered; four of the eleven were given an answer to a question that was not asked, and one
question an answer should take went to none. Each is pinned here.

  k01  "solar projects paired with storage" was given solar's share and battery storage's share (queue_fuel_shares)
  k04  "is wind, compared with a year ago" was given the report as it stands (queue_fuel_shares; the queue card too)
  k10  "real-time energy" was given day-ahead dollars, in a sentence that did not name the price (flat_load_dollars_tons)
  k12  "at ERCOT's North hub, against the South hub" was led by the widest and narrowest hubs (battery_spread_hubs)
  k16  "at ERCOT's Houston hub" was not picked at all: the word is a place the answer did not list (premium_years_count)

The made-up tables are those of the two answers' own test files, read here by path. RESEARCH_GENERAL is set to off for
each test and put back after.
"""
import importlib.util
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_dollars_tons as flat  # noqa: E402
import q_premium_years_count as prem  # noqa: E402
import q_queue_fuel_shares as shares  # noqa: E402
import q_queue_mw as queue  # noqa: E402
from research_common import NoData  # noqa: E402


def helper(name):
    """Another test file of this chain, loaded under a name of its own for its made-up tables."""
    spec = importlib.util.spec_from_file_location("c910_helper_" + name, os.path.join(ROOT, "tests", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old


class TheQueue(General):
    def test_a_pairing_of_two_technologies_is_refused_by_name(self):
        for q in ("What share of the MW in ERCOT's interconnection queue is in solar projects paired with storage?",
                  "What share of the MW in CAISO's interconnection queue is solar with storage?",
                  "What share of the projects in CAISO's interconnection queue are hybrids of solar and batteries?"):
            with self.assertRaises(NoData) as e:
                shares.read_question(q)
            self.assertIn("gives no share for a pairing of two", str(e.exception), q)

    def test_a_comparison_with_an_earlier_day_is_refused_by_both_queue_answers(self):
        for mod, q in ((shares, "What share of the MW in ERCOT's interconnection queue is wind, compared with a year ago?"),
                       (shares, "How has battery storage's share of the MW in CAISO's interconnection queue changed?"),
                       (queue, "How many MW of wind are active in ERCOT's interconnection queue, compared with a year ago?"),
                       (queue, "How much have the MW of solar active in CAISO's interconnection queue grown since January?")):
            with self.assertRaises(NoData) as e:
                mod.read_question(q)
            self.assertIn("does not compare it with an earlier day", str(e.exception), q)

    def test_what_they_read_before_is_still_read(self):
        self.assertEqual(shares.read_question("What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?"),
                         (["ERCOT", "CAISO"], ["battery", "solar", "gas"], "mw"))
        self.assertEqual(shares.read_question("What percentage of the projects active in the Southwest Power Pool's interconnection queue are battery storage projects?"),
                         (["SPP"], ["battery"], "projects"))
        self.assertEqual(queue.read_question(queue.EXAMPLE), ("ERCOT", None, "active"))
        self.assertEqual(queue.read_question("How many MW of battery storage are active in ERCOT's interconnection queue?"), ("ERCOT", "battery", "active"))
        self.assertEqual(queue.read_question("How many MW of solar projects have withdrawn from CAISO's interconnection queue?"), ("CAISO", "solar", "withdrawn"))


class TheFlatLoad(General):
    def test_real_time_is_refused_before_any_table_is_read(self):
        # session 23147: ERCOT's real time is read beside day-ahead (test 23147); CAISO's and SPP's stay refused before any table
        for q in ("What did a flat 300 MW load pay for real-time energy in CAISO in 2025?",
                  "What did a flat 300 MW load pay for energy in SPP in 2025 at real time prices, and how many tons of CO2 did it carry?"):
            with self.assertRaises(NoData) as e:
                flat.compute("a folder that does not exist", q)
            self.assertIn("day-ahead hourly prices", str(e.exception), q)

    def test_the_first_sentence_names_the_price_when_it_gives_dollars(self):
        h = helper("test_session23013_research_flat_load_dollars_tons")
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            h.tables(d)
            card = engine.answer(f"What would a flat 100 MW load have paid for energy at day-ahead prices in {h.YEAR} in ERCOT, against SPP and against CAISO?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            self.assertTrue(card["subtitle"].startswith(f"A flat 100 MW load in {h.YEAR}, at day-ahead prices: "), card["subtitle"])
            self.assertTrue(card["reproduced"]["python_all_matched"])
            tons = engine.answer(f"How many tons of CO2 would a flat 100 MW load have carried in {h.YEAR} in ERCOT, at the grid's average hourly rate?",
                                 in_dir=d, out_dir=out, checks=False, log=lambda *a: None)
            if tons["id"] == "flat_load_dollars_tons":      # a card with no dollars names no price
                self.assertNotIn("day-ahead prices", tons["subtitle"])


class TheSpreadAtTheHubsNamed(General):
    @classmethod
    def setUpClass(cls):
        cls.h = helper("test_session23013_research_battery_spread_hubs")
        cls.dir = tempfile.TemporaryDirectory()
        cls.h.table(cls.dir.name)

    @classmethod
    def tearDownClass(cls):
        cls.dir.cleanup()

    def ask(self, question):
        with tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.dir.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_hubs_named_lead_and_the_ranking_follows(self):
        h = self.h
        card = self.ask(f"In {h.YEAR}, what was the average daily gap between the four dearest and the four cheapest real-time hours at ERCOT's North hub, "
                        "against the South hub?")
        self.assertEqual(card["id"], "battery_spread_hubs", card.get("refusal"))
        north, south = 20 * h.SLOPE["HB_NORTH"], 20 * h.SLOPE["HB_SOUTH"]
        self.assertIn(f"was USD {north:,.2f} per MWh at ERCOT's North hub and USD {south:,.2f} per MWh at the South hub; of the four trading hubs it was "
                      "widest at West", card["subtitle"])
        self.assertIn("narrowest at Houston", card["subtitle"])
        self.assertIn("At ERCOT's North and South hubs, what was the average daily gap", card["answers"])
        self.assertEqual((card["numbers"]["widest_hub"], card["numbers"]["narrowest_hub"]), ("West", "Houston"))      # the numbers are as before
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_the_widest_and_narrowest_named_and_no_hub_named_read_as_before(self):
        h = self.h
        for q in (f"In {h.YEAR}, what was the average daily gap between the four dearest and the four cheapest real-time hours at ERCOT's West hub, against Houston?",
                  f"In {h.YEAR}, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours?"):
            card = self.ask(q)
            self.assertIn("was widest at ERCOT's West hub", card["subtitle"], q)
            self.assertIn("and narrowest at Houston", card["subtitle"], q)


class TheHoustonHub(General):
    def test_the_premium_count_is_picked_for_the_houston_hub(self):
        q = "In how many of the last five years was the evening premium at ERCOT's Houston hub at most 5 dollars per MWh?"
        m, why = engine.pick(q)
        self.assertIsNotNone(m, why)
        self.assertEqual(m.NAME, "premium_years_count")
        self.assertEqual(prem._hub(q), ("HB_HOUSTON", True))


if __name__ == "__main__":
    unittest.main()
