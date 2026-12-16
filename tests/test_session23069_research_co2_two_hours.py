"""Chain 910 (session 23069): the grid CO2-rate answer and the eighth thirty's jc04 and jc07, both picked by no answer at first asking.
"At which hour of the day was CAISO's grid cleanest on average in 2025?" lacked a word of the answer's second group; "How much dirtier was
ERCOT's grid at 7 p.m. than at noon on average in 2025?" lacked words of the first two and named two clock hours, which were refused as
parts of the day. Two clock hours set against each other are now read from the same 24 means; a window between two clock hours stays
refused. Pinned on a MADE-UP rate table (a pattern, not data: ERCOT 300 plus 10 for each hour after midnight on Central standard time;
CAISO 100 plus 10 for each hour away from noon on Pacific standard time), against arithmetic done in the test. No model is called.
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

YEAR = 2019
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:00:00Z") for i in range(8760)]
READ = "2020-02-02T02:02:02Z"
SHAPES = {"ERCO": lambda i: 300 + 10 * ((i % 24 - 6) % 24), "CISO": lambda i: 100 + 10 * abs((i % 24 - 8) % 24 - 12)}


def tables(folder):
    with open(os.path.join(folder, "carbon_intensity_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23069): carbon intensity\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,retrieved_at\n")
        for ba, fn in SHAPES.items():
            for i, t in enumerate(TS):
                f.write(f"eia930:{ba},intensity_demand,{t},{fn(i)},{READ}\n")


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        return getattr(engine.pick(question)[0], "NAME", None)


class ThePick(unittest.TestCase):
    def test_the_two_questions_come_here(self):
        self.assertEqual(pick("At which hour of the day was CAISO's grid cleanest on average in 2025?"), "grid_co2_rate")
        self.assertEqual(pick("How much dirtier was ERCOT's grid at 7 p.m. than at noon on average in 2025?"), "grid_co2_rate")


class TwoHours(unittest.TestCase):
    def test_two_clock_hours_set_against_each_other(self):
        self.assertEqual(q._two_hours("How much dirtier was ERCOT's grid at 7 p.m. than at noon?"), (19, 12))
        self.assertEqual(q._two_hours("Was the grid dirtier at 6 a.m. against 6 p.m.?"), (6, 18))
        self.assertIsNone(q._two_hours("What was ERCOT's carbon intensity from 10 a.m. to 4 p.m. in 2025?"))
        self.assertIsNone(q._two_hours("How dirty was ERCOT's grid at 7 p.m. in 2025?"))
        with self.assertRaises(NoData):
            q._two_hours("Was ERCOT's grid dirtier at 7 p.m. than at 7 p.m.?")

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "grid_co2_rate", card.get("refusal"))
        return card, card["numbers"]

    def test_one_grid(self):
        card, n = self.ask(f"How much dirtier was ERCOT's grid at 7 p.m. than at noon on average in {YEAR}?")
        self.assertEqual((n["ercot_first_named_hour"], n["ercot_second_named_hour"]), (19, 12))
        self.assertEqual((n["ercot_h19_kg_mwh"], n["ercot_h12_kg_mwh"], n["ercot_first_less_second_kg"]), (490.0, 420.0, 70.0))
        self.assertTrue(card["subtitle"].startswith(f"On an average day in {YEAR}, on ERCOT the hour from 19:00 carried 490.0 kg of CO2 per MWh and "
                                                    "the hour from 12:00 420.0 kg, 70.0 kg more (Central standard time all year)"), card["subtitle"])
        self.assertIn(". The cleanest hour of the day began at 00:00", card["subtitle"])

    def test_less_when_the_first_is_cleaner(self):
        card, n = self.ask(f"How much cleaner was CAISO's grid at noon than at 8 p.m. in {YEAR}?")
        self.assertEqual(n["caiso_first_less_second_kg"], -80.0)
        self.assertIn("the hour from 12:00 carried 100.0 kg of CO2 per MWh and the hour from 20:00 180.0 kg, 80.0 kg less", card["subtitle"])

    def test_a_window_stays_refused(self):
        # chain 910 (session 23184, the sixteenth thirty's rf04): a window between two clock hours was refused here as a part of the day; it
        # is read from the 24 hours of the day since then (tests/test_session23184_research_co2_windows.py). It is still not two hours named
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d:
            tables(d)
            rows, meta = q.compute(d, f"What was ERCOT's carbon intensity from 10 a.m. to 4 p.m. in {YEAR}?")
        self.assertEqual(meta["windows"], ["from 10 a.m. to 4 p.m."])
        self.assertIsNone(meta.get("named"))


if __name__ == "__main__":
    unittest.main()
