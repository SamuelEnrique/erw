"""Chain 910 (session 23203): a battery named only as who asks no longer keeps a question from the hub hour-of-the-day answer (the seventeenth
thirty's sa03, "For a battery at ERCOT's South hub, which clock hour carried the dearest mean real-time settlement across July 2025?", taken
by no answer: "batter" was in its AVOID words).

On session 23104's MADE-UP table (ERCOT's West hub, July 2019): each real-time interval is 10 + its local hour, but 40 in the hour beginning
21:00, so the real-time price is highest at 21:00 (40) and lowest at 00:00 (10). A question about a battery's own figures (what it earns, how
many MW of batteries) still does not come here. No warehouse table, no network and no model.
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
from test_session23104_research_ercot_hub_hour import write  # noqa: E402


class BatteryAsks(unittest.TestCase):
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

    def test_sa03_wording(self):
        card = self.ask("For a battery at ERCOT's West hub, which clock hour carried the dearest mean real-time settlement across July 2019?")
        self.assertEqual(card.get("id"), "ercot_hub_hour", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["rtm_high_hour"], n["rtm_high_usd"], n["rtm_low_hour"], n["rtm_low_usd"]), (21, 40.0, 0, 10.0))
        self.assertTrue(card["subtitle"].startswith("On the average day of July 2019 at ERCOT's West hub, the mean real-time price was highest in the "
                                                    "hour beginning 21:00 Central, USD 40.00 per MWh"), card["subtitle"])

    def test_a_batterys_own_figures_do_not_come_here(self):
        for q in ("How much would a 100 MW battery at ERCOT's West hub have earned by hour of the day in July 2019?",
                  "How many MW of batteries were operating at ERCOT's West hub, by hour of the day, in July 2019?",
                  "What was the battery arbitrage spread at ERCOT's West hub by hour of the day in July 2019?"):
            m, _ = engine.pick(q)
            self.assertNotEqual(getattr(m, "NAME", None), "ercot_hub_hour", q)


if __name__ == "__main__":
    unittest.main()
