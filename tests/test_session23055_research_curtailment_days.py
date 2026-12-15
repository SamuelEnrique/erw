"""Session 23055 (chain 910): on how many days a grid curtailed wind or solar, above an amount if named.

The seventh thirty's ia03, "On how many days of 2025 did CAISO curtail more than 10,000 MWh of wind and solar?", was given the year's
total MWh by the yearly answer. It is now the days answer's (q_curtailment_days), which counts the operators' own daily figures.

Small made-up daily tables in a temporary folder; no table of the warehouse, no network and no model.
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
import q_curtailment_days as days  # noqa: E402
from research_common import NoData  # noqa: E402

COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# made up: CAISO in 2024, solar on each day is its day of the month times 1,000 MWh, wind 0 but for 500 MWh on 1 January. So a day is
# above 20,000 MWh from the 21st on: 11 days in each of the seven 31-day months, 10 in each of the four 30-day months, 9 in February of
# 2024 (29 days): 77 + 40 + 9 = 126. At least 20,000 adds the 20th of each month: 138. The largest day is 31,000 MWh, first on 31 January.
# SPP in 2024: 5,000 MWh of wind on every day, no solar.


def all_days(year, skip=()):
    d = dt.date(year, 1, 1)
    while d.year == year:
        if d.isoformat() not in skip:
            yield d
        d += dt.timedelta(days=1)


def write_tables(folder, skip=()):
    for table, rows in (("caiso_curtailment_daily", [("caiso:ISO", d, d.day * 1000.0, 500.0 if (d.month, d.day) == (1, 1) else 0.0)
                                                    for d in all_days(2024, skip)]),
                        ("spp_curtailment_daily", [("spp:SPP", d, 0.0, 5000.0) for d in all_days(2024)])):
        with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            for line in (f"Energy Research Warehouse (ERW): {table} (a made-up copy for a test)",
                         "Shape: series (docs/datastandard.md v0). freq P1D.", "Retrieved: 20261215T010000Z (UTC) by a test",
                         f"Source: erw:{table} (made up)"):
                f.write("# " + line + "\n")
            f.write(",".join(COLUMNS) + "\n")
            for entity, day, solar, wind in rows:
                for fuel, value in (("solar", solar), ("wind", wind)):
                    r = dict.fromkeys(COLUMNS, "")
                    r.update({"entity": entity, "variable": f"curtailed_{fuel}_mwh", "ts_utc": f"{day.isoformat()}T00:00:00Z", "value": str(value),
                              "unit": "MWh", "freq": "P1D", "source": "made-up", "retrieved_at": "2026-11-05T23:18:25Z"})
                    f.write(",".join(r[c] for c in COLUMNS) + "\n")


class ThePick(unittest.TestCase):
    def pick(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.pick(question)

    def test_a_count_of_days_comes_here_and_the_years_mwh_stays_with_the_year(self):
        for q in ("On how many days of 2025 did CAISO curtail more than 10,000 MWh of wind and solar?",
                  "How many days in 2025 saw more than 20,000 MWh curtailed in CAISO?",
                  "On which day of 2025 did CAISO curtail the most solar?",
                  "On how many days of 2024 did the Southwest Power Pool curtail at least 5,000 MWh of wind?"):
            mod, why = self.pick(q)
            self.assertIsNotNone(mod, (q, why))
            self.assertEqual(mod.NAME, "curtailment_days", q)
        mod, _ = self.pick("How much wind and solar did CAISO curtail in 2025?")
        self.assertEqual(mod.NAME, "curtailment_year")
        mod, _ = self.pick("In how many hours of 2025 was CAISO curtailing solar?")
        self.assertEqual(mod.NAME, "caiso_curtailment_hours")


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_tables(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question, name):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=os.path.join(self.tmp.name, name), checks=True, log=lambda *_: None)

    def test_more_than_and_at_least_count_the_days_by_hand(self):
        card = self.ask("On how many days of 2024 did CAISO curtail more than 20,000 MWh of wind and solar?", "more")
        self.assertEqual(card["id"], "curtailment_days")
        self.assertEqual(card["numbers"]["days"], 126)
        self.assertEqual(card["numbers"]["days_period"], 366)
        self.assertEqual(card["numbers"]["top_day"], "2024-01-31")
        self.assertEqual(card["numbers"]["top_day_mwh"], 31000.0)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertTrue(card["subtitle"].startswith("On 126 of the 366 days of 2024, CAISO curtailed more than 20,000 MWh of wind and solar"), card["subtitle"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])
        card = self.ask("On how many days of 2024 did CAISO curtail at least 20,000 MWh of wind and solar?", "least")
        self.assertEqual(card["numbers"]["days"], 138)

    def test_which_day_leads_with_the_day(self):
        card = self.ask("On which day of 2024 did CAISO curtail the most solar?", "which")
        self.assertTrue(card["subtitle"].startswith("CAISO curtailed the most solar in a day of 2024 on 31 January 2024: 31,000 MWh"), card["subtitle"])

    def test_two_grids_side_by_side_on_the_days_counted(self):
        card = self.ask("On how many days of 2024 did CAISO curtail at least 5,000 MWh of wind and solar, against SPP?", "sides")
        self.assertEqual(card["sides"], ["CAISO", "SPP"])
        # CAISO: every day from the 5th of each month on (366 days less the 1st to the 4th of twelve months, 48: 318); SPP: every day
        self.assertTrue(card["subtitle"].startswith("Days of 2024 with at least 5,000 MWh of wind and solar curtailed: CAISO 318 days; SPP 366 days"),
                        card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])

    def test_spp_at_least_and_more_than_the_same_amount(self):
        self.assertEqual(self.ask("On how many days of 2024 did the Southwest Power Pool curtail at least 5,000 MWh of wind?", "spp1")["numbers"]["days"], 366)
        card = self.ask("On how many days of 2024 did the Southwest Power Pool curtail more than 5,000 MWh of wind?", "spp2")
        self.assertEqual(card["numbers"]["days"], 0)
        self.assertTrue(card["subtitle"].startswith("On 0 of the 366 days of 2024"), card["subtitle"])


class TheRefusals(unittest.TestCase):
    def test_a_missing_day_is_not_filled(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_tables(tmp, skip=("2024-06-15",))
            with self.assertRaises(NoData) as e:
                days.compute(tmp, "On how many days of 2024 did CAISO curtail solar?")
            self.assertIn("not held for every day of 2024: 1 of its days", str(e.exception))

    def test_what_this_answer_does_not_read_is_refused_by_name(self):
        for q, words in (("On how many days of 2025 did CAISO curtail more than 500 MW of solar?", "an amount in MW"),
                         ("How many days in a row did CAISO curtail solar in 2025?", "a run of days in a row"),
                         ("On how many days of 2025 did CAISO curtail less than 1,000 MWh of solar?", "below an amount"),
                         ("On how many days of 2024 and 2025 did CAISO curtail solar?", "more than one year")):
            with self.assertRaises(NoData) as e:
                days.read_question(q)
            self.assertIn(words, str(e.exception), q)


if __name__ == "__main__":
    unittest.main()
