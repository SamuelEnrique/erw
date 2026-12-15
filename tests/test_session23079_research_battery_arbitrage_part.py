"""Session 23079 (chain 910): what part of a modeled battery's year came from arbitrage (the ninth thirty's kb01).

"What did a 4-hour battery in ERCOT earn per MW in 2025, and how much of it came from energy arbitrage?" was refused by session 23045's
rule, written for what a battery would earn from arbitrage ALONE, which the model does not give. The part of the modeled total is held:
the energy part, set together with ancillary services. A question that asks what part of the total came from arbitrage now goes to the
battery year answer, whose card says the energy part for what it is; arbitrage asked any other way is refused by name, as before.

On test 23063's made-up table (2024, the energy part 600 USD per MW a month times the month's number, ancillary 400 times it); no table of
the warehouse, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import q_battery_year_revenue as year  # noqa: E402
from research_common import NoData  # noqa: E402
from test_session23063_research_battery_year import pick, write_table  # noqa: E402

KB01 = "What did a 4-hour battery in ERCOT earn per MW in 2025, and how much of it came from energy arbitrage?"
SAID = "energy arbitrage alone is not modeled"


class ThePick(unittest.TestCase):
    def test_a_part_of_the_total_goes_to_the_year_answer(self):
        for q in (KB01, "What share of a 2-hour battery's revenue in CAISO in 2024 came from arbitrage?",
                  "What did a 2-hour battery in ERCOT earn per MW in 2025, and what part of that came from energy arbitrage?"):
            self.assertEqual(pick(q)[0], "battery_year_revenue", q)

    def test_arbitrage_alone_is_refused_as_before(self):
        for q in ("What did a 4-hour battery in CAISO earn per MW from energy arbitrage alone over the last twelve months?",
                  "How much does energy arbitrage earn a 2-hour battery in ERCOT?",
                  "How much of a 2-hour battery's revenue in ERCOT in 2025 came from arbitrage alone?",
                  "What did a 2-hour battery in ERCOT earn from energy alone in 2025?"):
            name, why = pick(q)
            self.assertIsNone(name, q)
            self.assertTrue(any(SAID in r and "its energy and ancillary parts" in r for r in why[1]), (q, why))

    def test_arbitrage_in_the_year_answer_without_a_part_is_refused_by_name(self):
        with self.assertRaises(NoData) as e:
            year.read_question("What did a 4-hour battery in ERCOT earn per MW in 2025 in arbitrage?")
        self.assertIn(SAID, str(e.exception))


class TheCard(unittest.TestCase):
    def card(self, question):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            write_table(tmp)
            rows, meta = year.compute(tmp, question)
        n = year.numbers(rows)
        return year.card(rows, meta, n)["subtitle"]

    def test_the_energy_part_is_said_for_what_it_is(self):
        sub = self.card("What did a 2-hour battery in ERCOT earn per MW in 2024, and how much of it came from energy arbitrage?")
        self.assertIn("earned USD 78,000 per MW of rated power in 2024, with perfect foresight: USD 46,800 from energy, the charging and "
                      "discharging of a schedule set together with ancillary services (not what arbitrage alone would earn), and USD 31,200 "
                      "from ancillary services (40.0 percent of the total)", sub)
        self.assertNotIn(chr(0x2014), sub)

    def test_without_arbitrage_the_card_is_as_before(self):
        sub = self.card("What did a 2-hour battery in ERCOT earn per MW in 2024?")
        self.assertIn("USD 46,800 from energy and USD 31,200 from ancillary services (40.0 percent of the total)", sub)


if __name__ == "__main__":
    unittest.main()
