"""Chain 910 (session 23136): "how much of" the capacity that entered a queue in a year was built (the thirteenth thirty's ob03, "By MW, how
much of the gas capacity that entered CAISO's interconnection queue in 2016 was eventually built?", given no answer for want of a share
word), and a count of one said in the singular.

The pick is read on the engine; the sentence on MADE-UP rows written here: one gas request of 300 MW, a hybrid, withdrawn. No warehouse
table, no network and no model.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_queue_outcomes as outcomes  # noqa: E402

OB03 = "By MW, how much of the gas capacity that entered CAISO's interconnection queue in 2016 was eventually built?"
ROWS = [{"status": "withdrawn", "mw": 300.0, "hybrid": 1, "unsplit": 0}]


class HowMuchOf(unittest.TestCase):
    def test_ob03_is_this_answers(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            self.assertEqual(getattr(engine.pick(OB03)[0], "NAME", None), "queue_outcomes", engine.pick(OB03))
        self.assertEqual(outcomes.read_question(OB03), ("CAISO", "gas", 2016))

    def test_one_request_is_singular(self):
        meta = {"grid": "CAISO", "words": "CAISO", "fuel": "gas", "year": 2016, "no_year": 0, "by_mw": True, "of_entered": True, "tables": [],
                "asks": "", "question_text": OB03}
        out = outcomes.card(ROWS, meta, outcomes.numbers(ROWS))
        self.assertEqual(out["subtitle"], "Of the 300 MW of gas projects that entered CAISO's interconnection queue in 2016, 0.0% had reached operation "
                                          "by the end of 2025, 100.0% had withdrawn and 0.0% were still active or suspended, by MW; by count, 0.0%, "
                                          "100.0% and 0.0% of 1 project (Berkeley Lab's Queued Up file)")
        self.assertIn("1 of the projects that left is a hybrid, counted here because it names gas: its MW is the gas part only.", out["why"])


if __name__ == "__main__":
    unittest.main()
