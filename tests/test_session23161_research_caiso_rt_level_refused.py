"""Chain 910 (session 23161): a CAISO hub's real-time answer refuses a price level in dollars by name (found while mending the fifteenth
thirty's qe02): the engine's words drop "$", so the answer's AVOID words "above $" and the like never met a question, and "how often was
SP15's real-time price above $100?" was given the means and the intervals below zero.

On session 23160's MADE-UP table (SP15 over April 2019, written by that test's own function). No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, HERE)
import engine  # noqa: E402
from test_session23160_research_caiso_rt_vs_da import write  # noqa: E402


class Level(unittest.TestCase):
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

    def test_a_level_is_refused_by_name(self):
        for q in ("In April 2019, how often was SP15's real-time price above $100?",
                  "In April 2019, in how many 15-minute intervals was SP15's real-time price under 10 dollars per MWh?"):
            card = self.ask(q)
            self.assertNotEqual(card.get("id"), "caiso_hub_rt", q)
            self.assertIn("names a price level in dollars", card.get("refusal") or "", q)

    def test_what_stays_answered(self):
        self.assertEqual(self.ask("In April 2019, how often was SP15's real-time price below zero?").get("id"), "caiso_hub_rt")
        self.assertEqual(self.ask("In April 2019, what was SP15's average real-time price in $/MWh?").get("id"), "caiso_hub_rt")
        self.assertEqual(self.ask("In April 2019, in how many hours was SP15's real-time price above its day-ahead price?")["numbers"]
                         ["rt_above_da_hours"], 180)


if __name__ == "__main__":
    unittest.main()
