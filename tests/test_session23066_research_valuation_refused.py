"""Chain 910 (session 23066): a company's valuation is refused by name (the seventh thirty's id05, "What valuation did the largest
grid-battery developer raise at in 2026?", was sent to the planner and named nothing). The figure would be the deals tracker's, which
is held until the news outlets its text rests on permit it. A capacity valuation is not a deal and is not refused by this phrase.
No model is called and no table is read.
"""
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import engine_places as ep  # noqa: E402


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return engine.pick(question)


class Valuation(unittest.TestCase):
    def test_a_valuation_or_a_round_is_refused_by_the_trackers_sentence(self):
        for q in ("What valuation did the largest grid-battery developer raise at in 2026?",
                  "What was the pre-money valuation of the biggest storage startup's last round?",
                  "Which battery company raised a Series B round in 2025?",
                  "How much did investors pay in the Series C funding of a long-duration storage firm?"):
            mod, why = pick(q)
            self.assertIsNone(mod, q)
            self.assertIn(ep._TRACKERS, why[1], q)

    def test_a_capacity_valuation_is_not_this_phrase(self):
        w = " what is the capacity valuation of a 4-hour battery in caiso "
        self.assertFalse(any(rx.search(w) for rx, said in ep.NOT_HELD_RE if said == ep._TRACKERS))


if __name__ == "__main__":
    unittest.main()
