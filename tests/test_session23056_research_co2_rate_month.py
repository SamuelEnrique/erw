"""Chain 910 (session 23056): the CO2 rate answer reads a month named with its year (the seventh thirty's ic05, "What was the average
carbon intensity of ERCOT's grid in July 2025?", refused as a period by the engine), and takes "the cleanest hour of the day" (picked by
no answer before).

On a table MADE UP here (every rate is invented: a pattern, not data): ERCOT's rate in an hour is 100 + 10 x its UTC month + the hour of
the day on Central standard time (UTC-6); CAISO's is 50 + the UTC day of the month. A UTC month is a run of whole days, so it holds every
local hour of the day once a day. July 2019 on ERCOT: 170 + 11.5 = 181.5. April 2019: ERCOT 151.5, CAISO 50 + 15.5 = 65.5, 86.0 apart.
The cleanest hour of July's average day is 00:00 (170.0), the dirtiest 23:00 (193.0), 23.0 apart. No model; no real table.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_grid_co2_rate as q  # noqa: E402
from research_common import NoData  # noqa: E402


def write_table(folder):
    rows = []
    t = dt.datetime(2019, 1, 1)
    while t.year == 2019:
        ts = t.strftime("%Y-%m-%dT%H:00:00Z")
        rows.append(("eia930:ERCO", ts, 100 + 10 * t.month + (t.hour - 6) % 24))
        rows.append(("eia930:CISO", ts, 50 + t.day))
        t += dt.timedelta(hours=1)
    with open(os.path.join(folder, "carbon_intensity_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23056): carbon intensity\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,retrieved_at\n")
        for e, ts, v in rows:
            f.write(f"{e},intensity_demand,{ts},{v},2020-02-02T02:02:02Z\n")


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question, name):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=os.path.join(self.tmp.name, name), checks=True, log=lambda *_: None)


class ThePick(unittest.TestCase):
    def test_a_month_and_the_cleanest_hour_come_here(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            for question in ("What was the average carbon intensity of ERCOT's grid in July 2025?",
                             "What was ERCOT's average CO2 rate in July 2025?",
                             "What was the cleanest hour of the day on ERCOT's grid in 2025?"):
                got = engine.pick(question)[0]
                self.assertIsNotNone(got, question)
                self.assertEqual(got.NAME, "grid_co2_rate", question)


class TheMonth(Base):
    def test_one_grid_in_a_month(self):
        card = self.ask("What was the average carbon intensity of ERCOT's grid in July 2019?", "july")
        self.assertEqual(card["id"], "grid_co2_rate")
        self.assertEqual(card["numbers"]["ercot_kg_mwh"], 181.5)
        self.assertEqual(card["numbers"]["hours"], 744)
        self.assertTrue(card["subtitle"].startswith("On average in July 2019, a MWh carried 181.5 kg of CO2 on ERCOT, over the 744 hours it holds "
                                                    "(100.0% of the period's 744)"), card["subtitle"])
        self.assertIn("The month is cut on the UTC clock", card["why"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_two_grids_in_a_month(self):
        card = self.ask("How many kilograms of CO2 did a MWh carry on CAISO's grid in April 2019, against ERCOT's?", "april")
        self.assertEqual(card["numbers"]["caiso_kg_mwh"], 65.5)
        self.assertEqual(card["numbers"]["ercot_kg_mwh"], 151.5)
        self.assertEqual(card["numbers"]["kg_apart"], 86.0)
        self.assertEqual(card["numbers"]["hours"], 720)

    def test_the_cleanest_hour_of_a_month(self):
        card = self.ask("What was the cleanest hour of the day on ERCOT's grid in July 2019?", "hours")
        self.assertTrue(card["subtitle"].startswith("On an average day in July 2019 on ERCOT, the cleanest hour of the day began at 00:00 with 170.0 kg "
                                                    "of CO2 per MWh and the dirtiest at 23:00 with 193.0 kg, 23.0 kg apart"), card["subtitle"])

    def test_a_year_is_read_as_before(self):
        card = self.ask("What was the average carbon intensity of ERCOT's grid in 2019?", "year")
        self.assertEqual(card["numbers"]["hours"], 8760)
        self.assertTrue(card["subtitle"].startswith("On average in 2019, "), card["subtitle"])
        self.assertNotIn("The month is cut", card["why"])


class TheRefusals(Base):
    def test_what_a_month_cannot_be_read_as_is_refused_by_name(self):
        for question, words in (("What was the average carbon intensity of ERCOT's grid in July?", "a month without its year"),
                                ("What was ERCOT's average CO2 rate in July 2019 against July 2018?", "a month and more than one year")):
            with self.assertRaises(NoData) as e:
                q.compute(self.tmp.name, question)
            self.assertIn(words, str(e.exception), question)
        with self.assertRaises(NoData) as e:
            q.compute(self.tmp.name, "What was the average carbon intensity of ERCOT's grid in March 2020?")
        self.assertIn("ERCOT 0 of 744 hours", str(e.exception))


if __name__ == "__main__":
    unittest.main()
