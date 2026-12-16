"""Chain 910 (session 23188): a number of states asked of the retail price ranking (the sixteenth thirty's rf02, "Which five states had the
highest average commercial electricity price in 2025, in cents per kWh?", taken by no answer: the answer's third group named one state).

On session 23169's MADE-UP tables (its writer is imported), the industrial sector, 2019: each state at 60 USD per MWh plus its place in the
order of the codes, so Wyoming 11.00, West Virginia 10.90 and Wisconsin 10.80 cents per kWh are the three highest; New Mexico 5.00, Alaska
6.00 and Alabama 6.10 the three lowest; the US 7.00. No warehouse table, no network, no model.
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
from test_session23169_research_retail_price_states import write  # noqa: E402


class StatesCounted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_rf02_wording(self):
        card = self.ask("Which three states had the highest average industrial electricity price in 2019, in cents per kWh?")
        self.assertEqual(card.get("id"), "retail_price_states", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "The three states with the highest average industrial retail electricity price in 2019, in cents per kWh: "
                                           "Wyoming 11.00, West Virginia 10.90, Wisconsin 10.80. The lowest was New Mexico, 5.00. The US average was 7.00")

    def test_the_lowest_end_and_five(self):
        sub = self.ask("Which five states had the lowest average industrial electricity price in 2019?")["subtitle"]
        self.assertTrue(sub.startswith("The five states with the lowest average industrial retail electricity price in 2019, in cents per kWh: "
                                       "New Mexico 5.00, Alaska 6.00, Alabama 6.10, "), sub)

    def test_one_state_and_more_than_five(self):
        self.assertTrue(self.ask("Which state had the highest average industrial electricity price in 2019?")["subtitle"].startswith(
            "Wyoming had the highest average industrial retail electricity price in 2019"))
        self.assertIn("asks for 10 states", self.ask("Which ten states had the highest average industrial electricity price in 2019?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
