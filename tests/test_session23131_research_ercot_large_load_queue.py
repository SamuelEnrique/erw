"""Chain 910 (session 23131): ERCOT's large-load queue (its count of requests and the MW they ask for) refused by name (the thirteenth
thirty's od04, "How many large-load projects does ERCOT's latest report list, and how many MW do they request in all?", given no answer).

ERCOT shows the queue only as a picture of a chart, and the ERW reads no number off a picture; the refusal names what each report states
in words and the question it answers. engine_places.NOT_HELD_RE is read before any module; no table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

OD04 = "How many large-load projects does ERCOT's latest report list, and how many MW do they request in all?"


def ask(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
        return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)


class Queue(unittest.TestCase):
    def test_od04(self):
        for q in (OD04, "How many MW of large load have requested interconnection in ERCOT?",
                  "What is the number of large-load requests in Texas's queue?"):
            card = ask(q)
            self.assertEqual(card["id"], "research_refusal", q)
            self.assertIn("only as a picture of a chart, and the ERW reads no number off a picture", card["refusal"], q)
            self.assertIn("approved to energize", card["refusal"], q)

    def test_held_questions_are_not_caught(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            for q in ("How many MW of large load had ERCOT approved to energize, and how many were observed running, in its latest report held?",
                      "How much of the large load ERCOT has approved to energize was drawing power at its joint peak?"):
                got, why = engine.pick(q)
                self.assertIsNotNone(got, (q, why))


if __name__ == "__main__":
    unittest.main()
