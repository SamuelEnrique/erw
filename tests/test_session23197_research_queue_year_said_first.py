"""Chain 910 (session 23197): a year of entry said before the word of entry (the seventeenth thirty's sd01, "In 2022, how many storage requests
joined CAISO's queue, totaling how many MW?", refused as a queue "as of a year named").

On session 23165's MADE-UP lbnl_interconnection_queue (region ERCOT): queue year 2021 holds 4 solar requests, 640 MW (2 withdrawn, 300 MW;
1 operating, 300; 1 active, 40) and a wind farm of 500. So "In 2021, how many solar projects entered ERCOT's queue" reads as "entered ... in
2021", and a year said first with no word of entry after it stays refused. No warehouse table, no network and no model.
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
from test_session23165_research_queue_entry_year import write  # noqa: E402


class YearSaidFirst(unittest.TestCase):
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

    def test_the_year_said_first(self):
        card = self.ask("In 2021, how many solar requests joined ERCOT's queue, totaling how many MW?")
        self.assertEqual(card.get("id"), "queue_mw", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["projects"], n["mw"], n["withdrawn_projects"], n["operating_projects"], n["active_projects"]), (4, 640.0, 2, 1, 1))
        self.assertTrue(card["subtitle"].startswith("4 solar requests entered ERCOT's interconnection queue in 2021, 640 MW requested"), card["subtitle"])

    def test_during_reads_the_same(self):
        n = self.ask("During 2021, how many wind projects entered ERCOT's interconnection queue, and how many MW?")["numbers"]
        self.assertEqual((n["projects"], n["mw"]), (1, 500.0))

    def test_a_year_with_no_word_of_entry_stays_refused(self):
        self.assertIn("not as of a year named", self.ask("In 2021, how many solar requests were active in ERCOT's queue?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
