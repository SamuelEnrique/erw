"""Chain 910 (session 23057): the CO2 rate answer counts the hours whose rate was above or below a rate named in kg per MWh (the seventh
thirty's id04, "In how many hours of 2025 was CAISO's grid cleaner than 100 kg of CO2 per MWh?", refused as one hour by its date).

On a table MADE UP here (every rate is invented: a pattern, not data): ERCOT's rate in an hour is 100 + 10 x its UTC month + the hour of
the day on Central standard time (UTC-6); CAISO's is 50 + the UTC day of the month. Each UTC day holds every local hour once.
  July 2019, ERCOT (170 + hour): below 180, the hours 0 to 9, 10 x 31 = 310; at or below 180, 11 x 31 = 341; above 190, 3 x 31 = 93.
  2019, ERCOT below 150 (10 x month + hour under 50): January 744, February 672, March 31 x 20 = 620, April 30 x 10 = 300: 2,336 of 8,760.
  April 2019 below 160: CAISO every hour (720), ERCOT the hours 0 to 19, 20 x 30 = 600.
No model; no real table.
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
    with open(os.path.join(folder, "carbon_intensity_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23057): carbon intensity\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,retrieved_at\n")
        t = dt.datetime(2019, 1, 1)
        while t.year == 2019:
            ts = t.strftime("%Y-%m-%dT%H:00:00Z")
            f.write(f"eia930:ERCO,intensity_demand,{ts},{100 + 10 * t.month + (t.hour - 6) % 24},2020-02-02T02:02:02Z\n")
            f.write(f"eia930:CISO,intensity_demand,{ts},{50 + t.day},2020-02-02T02:02:02Z\n")
            t += dt.timedelta(hours=1)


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


class TheCount(Base):
    def test_below_at_or_below_and_above(self):
        for question, met in (("In how many hours of July 2019 was ERCOT's grid cleaner than 180 kg of CO2 per MWh?", 310),
                              ("In how many hours of July 2019 was ERCOT's grid at or below 180 kg of CO2 per MWh?", 341),
                              ("In how many hours of July 2019 was ERCOT's grid dirtier than 190 kg of CO2 per MWh?", 93)):
            card = self.ask(question, f"c{met}")
            self.assertEqual(card["id"], "grid_co2_rate", question)
            self.assertEqual(card["numbers"]["ercot_hours_meeting"], met, question)
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertTrue(card["subtitle"].startswith("In July 2019, ERCOT's grid rate was above 190 kg of CO2 per MWh in 93 of the 744 hours it holds "
                                                    "(12.5%); the period has 744 hours, and the rate's mean over the hours held was 181.5 kg"),
                        card["subtitle"])
        self.assertIn("An hour is counted when the grid's average rate in it", card["why"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_a_year_and_its_share_of_the_hours(self):
        card = self.ask("What share of the hours of 2019 was ERCOT's grid below 150 kg of CO2 per MWh?", "year")
        self.assertEqual(card["numbers"]["ercot_hours_meeting"], 2336)
        self.assertEqual(card["numbers"]["ercot_share_meeting_pct"], round(2336 / 8760 * 100, 4))
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])

    def test_two_grids_over_the_same_hours(self):
        card = self.ask("How many hours of April 2019 was ERCOT's grid cleaner than 160 kg of CO2 per MWh, against CAISO's?", "two")
        self.assertEqual(card["numbers"]["caiso_hours_meeting"], 720)
        self.assertEqual(card["numbers"]["ercot_hours_meeting"], 600)
        self.assertTrue(card["subtitle"].startswith("In April 2019, the grid rate was below 160 kg of CO2 per MWh in 720 hours on CAISO (100.0%) "
                                                    "and 600 hours on ERCOT (83.3%), of the same 720 hours"), card["subtitle"])

    def test_grams_per_kwh_is_the_same_number(self):
        card = self.ask("In how many hours of July 2019 was ERCOT's grid cleaner than 180 g of CO2 per kWh?", "grams")
        self.assertEqual(card["numbers"]["ercot_hours_meeting"], 310)
        self.assertIn(q.KWH_SAME, card["why"])

    def test_a_mean_is_still_a_mean(self):
        card = self.ask("What was the average carbon intensity of ERCOT's grid in July 2019?", "mean")
        self.assertNotIn("ercot_hours_meeting", card["numbers"])
        self.assertTrue(card["subtitle"].startswith("On average in July 2019, "), card["subtitle"])


class TheRefusals(Base):
    def test_what_the_count_does_not_read_is_refused_by_name(self):
        for question, words in (
                ("In how many hours of 2019 was ERCOT's grid clean, in kg of CO2 per MWh?", "names no rate in kilograms of CO2 per MWh"),
                # session 23166: tons per MWh are read in kilograms (test 23166); tons per kWh stay refused
                ("In how many hours of 2019 was ERCOT's grid cleaner than 0.2 tons of CO2 per kWh?", "a rate in tons per kWh"),
                ("In how many hours of 2019 was ERCOT's grid cleaner than 0.2 kg of CO2 per kWh?", "a rate in kg per kWh"),
                ("In how many hours of 2019 was ERCOT's grid below 200 kg and above 150 kg of CO2 per MWh?", "more than one rate"),
                ("In how many hours of 2019 was ERCOT's marginal CO2 rate below 500 kg per MWh?", "at the marginal rate"),
                ("Which hours of the day was ERCOT's grid below 180 kg of CO2 per MWh in 2019?", "the hours of the day and a rate")):
            with self.assertRaises(NoData) as e:
                q.compute(self.tmp.name, question)
            self.assertIn(words, str(e.exception), question)

    def test_one_hour_by_its_date_is_still_refused(self):
        with self.assertRaises(NoData) as e:
            q.compute(self.tmp.name, "Which day of 2019 was ERCOT's grid cleanest, in kg of CO2 per MWh?")
        self.assertIn("one hour or one day of the period by its date", str(e.exception))


if __name__ == "__main__":
    unittest.main()
