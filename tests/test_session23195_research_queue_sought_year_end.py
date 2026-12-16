"""Chain 910 (session 23195): "sought interconnection during a year" and "as of year-end 2025" in the queue-outcomes answer (the seventeenth
thirty's sb02, "What fraction of the wind MW that sought ERCOT interconnection during 2020 had been withdrawn as of year-end 2025?", given to
the wind and solar share answer, whose table is not on this machine).

On session 23032's MADE-UP lbnl_interconnection_queue: CAISO's batteries that entered in 2021 are 100 MW operating, 200 and 50 withdrawn, 300
active and 40 suspended, 690 MW in 5 projects. So 36.2% of the MW had withdrawn, 14.5% reached operation and 49.3% were still waiting; by
count 40.0%, 20.0% and 40.0%. No warehouse table, no network, no model.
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
import q_queue_outcomes as mod  # noqa: E402
from research_common import NoData  # noqa: E402
from test_session23032_research_queue_outcomes_as_of import write_table  # noqa: E402

SB02 = "What fraction of the battery MW that sought CAISO interconnection during 2021 had been withdrawn as of year-end 2025?"


class SoughtYearEnd(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_withdrawn_share_leads(self):
        card = self.ask(SB02)
        self.assertEqual(card.get("id"), "queue_outcomes", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "Of the 690 MW of battery projects that entered CAISO's interconnection queue in 2021, 36.2% had withdrawn by "
                                           "the end of 2025; 14.5% had reached operation and 49.3% were still active or suspended, by MW; by count, "
                                           "40.0% had withdrawn, 20.0% reached operation and 40.0% were still waiting, of 5 projects (Berkeley Lab's "
                                           "Queued Up file)")

    def test_year_end_is_the_file_s_own_day(self):
        self.assertEqual(mod.read_question(SB02), ("CAISO", "battery", 2021))
        for tail in ("as of the year end of 2025", "at year end 2025", "by year-end 2025"):
            self.assertEqual(mod.read_question(SB02.replace("as of year-end 2025", tail)), ("CAISO", "battery", 2021), tail)
        with self.assertRaises(NoData) as e:
            mod.read_question(SB02.replace("2025", "2024"))
        self.assertIn("at the end of 2024", str(e.exception))

    def test_both_outcomes_keep_their_order(self):
        sub = self.ask("Of the battery MW that entered CAISO's interconnection queue in 2021, what share reached operation and what share withdrew?")["subtitle"]
        self.assertTrue(sub.startswith("Of the 690 MW of battery projects that entered CAISO's interconnection queue in 2021, 14.5% had reached operation"), sub)


if __name__ == "__main__":
    unittest.main()
