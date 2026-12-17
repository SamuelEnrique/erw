"""Chain 910 (session 23095): a span of whole months named (research_common.month_span), read by the yearly curtailment answer (the eleventh
thirty's ma03, "How much solar did CAISO curtail over March through May 2025, in MWh?", given May 2025 alone).

The months of the span are summed, every one held, against the same months a year before. A span across a year's end names its years; a
span of more than twelve months, or one whose end is before its start, is refused by name. Pinned on test 23078's MADE-UP copy of
iso_curtailment_monthly: CAISO's solar 1,000 MWh x (year - 2018) a month and its wind 100 a month, 2019 to 2025; SPP's wind lacks
December 2018. No table of the warehouse, no network and no model.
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
from research_common import NoData, month_span  # noqa: E402
from test_session23078_research_curtailment_years import write_table  # noqa: E402


class TheSpan(unittest.TestCase):
    def test_the_ways_a_span_is_written(self):
        three = ["2025-03", "2025-04", "2025-05"]
        for q in ("How much solar did CAISO curtail over March through May 2025?", "from March to May 2025", "March 2025 to May 2025",
                  "between March and May 2025", "March-May 2025"):
            self.assertEqual(month_span(q), ("2025-03", "2025-05", three, "March to May 2025"), q)
        self.assertEqual(month_span("from December 2024 to February 2025")[2], ["2024-12", "2025-01", "2025-02"])
        self.assertEqual(month_span("from December to February 2025")[3], "December 2024 to February 2025")

    def test_no_span(self):
        for q in ("How much solar did CAISO curtail in May 2025?", "How much solar did CAISO curtail in 2025?", "from 2023 to 2025", None):
            self.assertIsNone(month_span(q), q)

    def test_refused_spans(self):
        with self.assertRaises(NoData):
            month_span("from January 2024 to March 2025")
        with self.assertRaises(NoData):
            month_span("from May 2025 to March 2025")


class TheAnswer(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_ma03(self):
        card = self.ask("How much solar did CAISO curtail over March through May 2025, in MWh?")
        self.assertEqual(card["id"], "curtailment_year", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["mwh"], n["mwh_year_before"], n["months"]), (21000.0, 18000.0, 3))
        self.assertTrue(card["subtitle"].startswith("Over March to May 2025, CAISO curtailed 21,000 MWh of solar, up 16.7% from 18,000 MWh in "
                                                    "March to May 2024"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_across_a_year_s_end(self):
        card = self.ask("How much wind and solar did CAISO curtail from December 2024 to February 2025?")
        self.assertEqual(card["id"], "curtailment_year", card.get("refusal"))
        self.assertEqual((card["numbers"]["mwh"], card["numbers"]["mwh_year_before"]), (20300.0, 17300.0))
        self.assertIn("in December 2023 to February 2024", card["subtitle"])

    def test_a_month_not_held_is_named(self):
        card = self.ask("How much wind did the Southwest Power Pool curtail from December 2018 to February 2019?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("not held: 2018-12", card["refusal"])

    def test_one_month_and_one_year_as_before(self):
        card = self.ask("How much solar did CAISO curtail in May 2025?")
        self.assertEqual((card["numbers"]["mwh"], card["numbers"]["mwh_year_before"]), (7000.0, 6000.0))
        card = self.ask("How much solar did CAISO curtail in 2025?")
        self.assertEqual((card["numbers"]["mwh"], card["numbers"]["months"]), (84000.0, 12))


if __name__ == "__main__":
    unittest.main()
