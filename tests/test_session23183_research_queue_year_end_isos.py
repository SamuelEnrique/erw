"""Chain 910 (session 23183): ERCOT's and CAISO's queues at the end of the year Berkeley Lab's file names, read from that file (the sixteenth
thirty's rd03, "How many GW of solar requests sat active in CAISO's interconnection queue at the end of 2025, against storage requests?",
refused: CAISO's own report stands on the day read).

On session 23151's MADE-UP lbnl_interconnection_queue (its rows are reused here under the region CAISO, and the file's columns are session
23012's): CAISO's active requests are a battery of 100 MW, a solar and battery hybrid the file splits (200 and 50), a hybrid whose MW it gives
under solar only (300 in all) and a wind farm of 40; a battery of 70 MW withdrew. So 3 solar-or-battery requests each: solar 2 requests of
200 + 300 = 500 MW, battery 3 of 100 + 50 + 300 = 450 MW. CAISO's own report is not written, so it cannot be read. No warehouse table, no
network, no model.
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
from test_session23151_research_queue_year_end import write  # noqa: E402


def write_caiso(folder):
    write(folder)
    path = os.path.join(folder, "lbnl_interconnection_queue.csv")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text.replace(",SPP,", ",CAISO,"))


class YearEndIsos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_caiso(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_rd03_wording(self):
        card = self.ask("How many GW of solar requests sat active in CAISO's interconnection queue at the end of 2025, against storage requests?")
        self.assertEqual(card.get("id"), "queue_mw", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["solar_projects"], n["solar_mw"], n["battery_storage_projects"], n["battery_storage_mw"], n["sides_apart"]),
                         (2, 500.0, 3, 450.0, 50.0))
        self.assertIn("CAISO's own queue report, as held, stands on the day it was read, so CAISO's queue at the end of 2025 is read from Berkeley "
                      "Lab's file", card["why"])

    def test_one_fuel_and_what_stays_refused(self):
        n = self.ask("How many battery storage requests were still active in CAISO's interconnection queue at the end of 2025, and how many MW?")["numbers"]
        self.assertEqual((n["projects"], n["mw"]), (3, 450.0))
        card = self.ask("How many battery storage requests were active in CAISO's interconnection queue at the end of 2024?")
        self.assertIn("gives the queues at the end of 2025", card.get("refusal") or "")

    def test_a_count_asked_in_its_own_words_stays_both(self):
        card = self.ask("How many solar requests, and how many GW, sat active in CAISO's queue at the end of 2025, against storage?")
        self.assertIn("both the projects and their MW", card.get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
