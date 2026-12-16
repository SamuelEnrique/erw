"""Chain 910 (session 23166): the CO2 rate answer counts hours against a rate named in tons, tonnes or pounds per MWh, read in kilograms (the
fifteenth thirty's qf03, "In how many hours of 2025 did ERCOT's grid emit less than 0.2 tons of CO2 per MWh?", refused for its unit).

On session 23057's MADE-UP table (written by that test's own function): ERCOT's rate in an hour of July 2019 is 170 + the hour of the day on
Central standard time. Below 180 kg: the hours 0 to 9, 310 hours. So below 0.18 tons (180 kg) is 310, and above 0.19 tonnes (190 kg) is 93.
Above 400 pounds per MWh (181.436948 kg): the hours 12 to 23, 12 x 31 = 372. No model; no real table.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "warehouse", "analysis", "research"))
sys.path.insert(0, HERE)
import engine  # noqa: E402
import q_grid_co2_rate as q  # noqa: E402
from research_common import NoData  # noqa: E402
from test_session23057_research_co2_hours_counted import write_table  # noqa: E402


class Tons(unittest.TestCase):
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

    def test_qf03_wording_tons(self):
        card = self.ask("In how many hours of July 2019 did ERCOT's grid emit less than 0.18 tons of CO2 per MWh?")
        self.assertEqual(card.get("id"), "grid_co2_rate", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["numbers"]["ercot_hours_meeting"], 310)
        self.assertTrue(card["subtitle"].startswith("In July 2019, ERCOT's grid rate was below 0.18 tons of CO2 per MWh (180 kg) in 310 of the 744 hours"),
                        card["subtitle"])
        self.assertIn("a ton is read as a metric ton (1,000 kg)", card["why"])
        self.assertIn("in US short tons (907.18474 kg) the rate would be 163.3 kg", card["why"])

    def test_tonnes_and_pounds(self):
        card = self.ask("In how many hours of July 2019 was ERCOT's grid dirtier than 0.19 tonnes of CO2 per MWh?")
        self.assertEqual(card["numbers"]["ercot_hours_meeting"], 93)
        self.assertIn("a tonne is 1,000 kg.", card["why"])
        card = self.ask("In how many hours of July 2019 was ERCOT's grid above 400 lbs of CO2 per MWh?")
        self.assertEqual(card["numbers"]["ercot_hours_meeting"], 372)
        self.assertIn("above 400 pounds of CO2 per MWh (181.4 kg)", card["subtitle"])

    def test_per_kwh_still_refused(self):
        with self.assertRaises(NoData) as e:
            q.compute(self.tmp.name, "In how many hours of 2019 was ERCOT's grid cleaner than 0.2 tons of CO2 per kWh?")
        self.assertIn("a rate in tons per kWh", str(e.exception))


if __name__ == "__main__":
    unittest.main()
