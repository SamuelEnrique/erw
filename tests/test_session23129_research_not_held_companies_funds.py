"""Chain 910 (session 23129): which company stands to gain, and a fund's capital left to invest, refused by name (the thirteenth thirty's
oc05, "Which listed independent power producers stand to gain most from data center demand over the next three years?", and od05, "Which
climate funds have the most dry powder left for grid software startups?", each sent to the planner, naming nothing).

engine_places.NOT_HELD_RE is read before any module; no table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

OC05 = "Which listed independent power producers stand to gain most from data center demand over the next three years?"
OD05 = "Which climate funds have the most dry powder left for grid software startups?"


def ask(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class ByName(unittest.TestCase):
    def test_oc05(self):
        for q in (OC05, "Which utilities are best positioned for the data center boom?", "Which stocks benefit from rising ERCOT prices?"):
            card = ask(q)
            self.assertEqual(card["id"], "research_refusal", q)
            self.assertIn("which company stands to gain is neither", card["refusal"], q)

    def test_od05(self):
        for q in (OD05, "How much did climate venture funds raise in 2025?", "What fund sizes are infrastructure funds closing at?"):
            card = ask(q)
            self.assertEqual(card["id"], "research_refusal", q)
            self.assertIn("no figure of investment funds is held", card["refusal"], q)

    def test_held_questions_are_not_caught(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            for q in ("What reserve margin does ERCOT's capacity report give for summer 2027?",
                      "How much did US data center construction spending grow from 2024 to 2025?"):
                got, _ = engine.pick(q)
                self.assertIsNotNone(got, q)


if __name__ == "__main__":
    unittest.main()
