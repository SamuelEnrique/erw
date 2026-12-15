"""Chain 910 (session 23118): a round's terms and a Series round closed or led are refused by name (the twelfth thirty's nc05, "What revenue
multiples are battery developers raising growth rounds at right now?", and nd05, "Which long-duration storage startups closed a Series A this
year, and who led them?", each sent to the planner and naming nothing). The reason is the deal tracker's, held by license.

The refusal is made before any table is read: an empty folder stands for the warehouse. No network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

TRACKERS = "the ERW's trackers of deals and data center projects rest on news outlets' text and are held until they permit it (license needed)"


class DealTerms(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=d, out_dir=out, checks=False, log=lambda *a: None)

    def test_refused_by_name(self):
        for q in ("What revenue multiples are battery developers raising growth rounds at right now?",
                  "Which long-duration storage startups closed a Series A this year, and who led them?",
                  "What EV-to-revenue multiple did the last solar developer sale fetch?",
                  "Which investors led the seed rounds of geothermal companies in 2025?"):
            self.assertIn(TRACKERS, self.ask(q).get("refusal") or "", q)

    def test_a_time_series_is_not_a_round(self):
        self.assertNotIn(TRACKERS, self.ask("What was the monthly time series of ERCOT's North hub day-ahead price in 2025?").get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
