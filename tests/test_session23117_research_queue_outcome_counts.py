"""Chain 910 (session 23117): the outcomes of the projects that entered a queue in a year, asked as counts (the twelfth thirty's nb03, "Of the
projects that entered SPP's interconnection queue in 2018, how many withdrew and how many reached operation?", taken by the queue card and
refused for naming 2018).

The pick is read on the engine; the sentence on session 23019's MADE-UP four requests of one year (one operating, two withdrawn, one active).
No warehouse table, no network and no model.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_queue_outcomes as outcomes  # noqa: E402

NB03 = "Of the projects that entered SPP's interconnection queue in 2018, how many withdrew and how many reached operation?"
ROWS = [{"status": s, "mw": 100.0, "hybrid": 0, "unsplit": 0} for s in ("operating", "withdrawn", "withdrawn", "active")]


def sentence(question):
    meta = {"grid": "CAISO", "words": "CAISO", "fuel": "solar", "year": 2019, "no_year": 0, "by_mw": False, "of_entered": True, "tables": [],
            "asks": "", "question_text": question}
    return outcomes.card(ROWS, meta, outcomes.numbers(ROWS))["subtitle"]


class Counts(unittest.TestCase):
    def test_nb03_is_this_answers(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            self.assertEqual(getattr(engine.pick(NB03)[0], "NAME", None), "queue_outcomes", engine.pick(NB03))

    def test_counts_first_in_the_order_asked(self):
        self.assertEqual(sentence("Of the solar projects that entered CAISO's queue in 2019, how many withdrew and how many reached operation?"),
                         "Of the 4 solar projects that entered CAISO's interconnection queue in 2019, by the end of 2025, 2 had withdrawn (50.0%), 1 had "
                         "reached operation (25.0%) and 1 was still active or suspended (25.0%) (Berkeley Lab's Queued Up file)")
        self.assertIn("by the end of 2025, 1 had reached operation (25.0%), 2 had withdrawn (50.0%)",
                      sentence("Of the solar projects that entered CAISO's queue in 2019, how many were built and how many withdrew?"))

    def test_a_share_asked_reads_as_before(self):
        self.assertTrue(sentence("What share of the solar projects that entered CAISO's queue in 2019 reached operation?").startswith(
            "Of the 4 solar projects that entered CAISO's interconnection queue in 2019, 25.0% had reached operation by the end of 2025"))
        self.assertTrue(sentence("How many MW of the solar projects that entered CAISO's queue in 2019 reached operation, as a share?").startswith(
            "Of the 4 solar projects that entered CAISO's interconnection queue in 2019, 25.0%"))


if __name__ == "__main__":
    unittest.main()
