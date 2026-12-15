"""Session 23078 (chain 910): in which whole year of a span a grid curtailed the most (or the least) wind or solar.

The ninth thirty's ka08, "Which year since 2021 saw the most wind curtailment in the Southwest Power Pool?", was taken at the pick by the
curtailment-growth answer, which refused the year it named. A new answer (q_curtailment_years) reads the ERW's monthly curtailment table,
sums each whole year and names the year with the most (or the least); a year in the span not held whole is refused by name.

A small made-up monthly table in a temporary folder; no table of the warehouse, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_curtailment_years as years  # noqa: E402
from research_common import NoData  # noqa: E402

KA08 = "Which year since 2021 saw the most wind curtailment in the Southwest Power Pool?"
COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# made up: SPP wind, each month of a year is the year's figure below in MWh (so a year is twelve times it); 2018 holds eleven months.
# SPP solar is 10 MWh a month in every year held. CAISO wind 100 MWh a month, 2019 to 2025.
SPP_WIND = {2017: 150.0, 2018: 50.0, 2019: 100.0, 2020: 300.0, 2021: 200.0, 2022: 400.0, 2023: 700.0, 2024: 900.0, 2025: 800.0}


def write_table(folder):
    with open(os.path.join(folder, "iso_curtailment_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in ("Energy Research Warehouse (ERW): iso_curtailment_monthly (a made-up copy for a test)", "Shape: series (docs/datastandard.md v0). freq P1M.",
                     "Retrieved: 20261215T060000Z (UTC) by a test", "Source: erw:iso_curtailment_monthly (made up)"):
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")

        def row(entity, variable, y, m, value):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity": entity, "variable": variable, "ts_utc": f"{y}-{m:02d}-01T00:00:00Z", "value": str(value), "unit": "MWh", "freq": "P1M",
                      "source": "made-up", "retrieved_at": "2026-09-29T01:09:38Z"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")
        for y, v in SPP_WIND.items():
            for m in range(1, 13 if y != 2018 else 12):
                row("spp:SPP", "curtailed_wind_mwh", y, m, v)
                row("spp:SPP", "curtailed_solar_mwh", y, m, 10.0)
        for y in range(2019, 2026):
            for m in range(1, 13):
                row("caiso:ISO", "curtailed_wind_mwh", y, m, 100.0)
                row("caiso:ISO", "curtailed_solar_mwh", y, m, 1000.0 * (y - 2018))


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class ThePick(unittest.TestCase):
    def test_the_year_with_the_most_comes_here(self):
        for q in (KA08, "In which year did CAISO curtail the most solar, over the last five years?",
                  "How much wind did the Southwest Power Pool curtail each year from 2021 to 2025?",
                  "Which year since 2020 had the least solar curtailment in CAISO?"):
            self.assertEqual(pick(q)[0], "curtailment_years", q)

    def test_the_neighbours_stay_where_they_were(self):
        self.assertEqual(pick("How much wind did the Southwest Power Pool curtail in 2024?")[0], "curtailment_year")
        self.assertEqual(pick("In which month of 2025 did CAISO curtail the most solar, and how many MWh?")[0], "curtailment_year")
        self.assertEqual(pick("What was CAISO's largest single day of wind curtailment in 2024?")[0], "curtailment_days")


class TheCard(unittest.TestCase):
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

    def test_since_a_year_names_the_most_and_the_least(self):
        card = self.ask(KA08, "since")
        self.assertEqual(card["id"], "curtailment_years")
        n = card["numbers"]
        self.assertEqual((n["first_year"], n["last_year"], n["years"]), (2021, 2025, 5))
        self.assertEqual((n["top_year"], n["top_year_mwh"], n["low_year"], n["low_year_mwh"]), (2024, 10800.0, 2021, 2400.0))
        self.assertTrue(card["subtitle"].startswith("Of the whole years 2021 to 2025, the Southwest Power Pool curtailed the most wind in 2024: "
                                                    "10,800 MWh; the least in 2021, 2,400 MWh"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
        self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_the_least_and_each_year(self):
        card = self.ask("Which year since 2020 had the least wind curtailment in the Southwest Power Pool?", "least")
        self.assertTrue(card["subtitle"].startswith("Of the whole years 2020 to 2025, the Southwest Power Pool curtailed the least wind in 2021: 2,400 MWh; "
                                                    "the most in 2024, 10,800 MWh"), card["subtitle"])
        card = self.ask("How much wind did the Southwest Power Pool curtail each year from 2022 to 2024?", "each")
        self.assertTrue(card["subtitle"].startswith("In each whole year from 2022 to 2024, the Southwest Power Pool curtailed wind: 2022 4,800 MWh; "
                                                    "2023 8,400 MWh; 2024 10,800 MWh. The most was in 2024"), card["subtitle"])

    def test_no_span_named_is_the_years_held_without_a_break(self):
        card = self.ask("Which year saw the most wind curtailment in the Southwest Power Pool?", "none")
        self.assertEqual((card["numbers"]["first_year"], card["numbers"]["last_year"]), (2019, 2025))
        self.assertIn("the whole years held without a break, 2019 to 2025", card["why"])

    def test_the_last_n_years(self):
        card = self.ask("In which year did CAISO curtail the most solar, over the last three years?", "last")
        self.assertEqual((card["numbers"]["first_year"], card["numbers"]["top_year"], card["numbers"]["top_year_mwh"]), (2023, 2025, 84000.0))


class TheRefusals(unittest.TestCase):
    def test_a_year_not_held_whole_is_named(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_table(tmp)
            with self.assertRaises(NoData) as e:
                years.compute(tmp, "Which year since 2016 saw the most wind curtailment in the Southwest Power Pool?")
            self.assertIn("2016 is before the first whole year held", str(e.exception))
            with self.assertRaises(NoData) as e:
                years.compute(tmp, "Which year from 2017 to 2021 saw the most wind curtailment in the Southwest Power Pool?")
            self.assertIn("not held for every month of 2018 (11 of 12 months)", str(e.exception))

    def test_what_this_answer_does_not_read(self):
        for q, words in (("Which year saw the most curtailment in ERCOT?", "ERCOT"),
                         ("Which year since 2021 saw the most wind curtailment in March in the Southwest Power Pool?", "a month"),
                         ("Which year saw the most wind curtailment in the Southwest Power Pool in 2024?", "names one year"),
                         ("Which year saw the most wind curtailment in the first quarter in the Southwest Power Pool?", "quarter")):
            with self.assertRaises(NoData) as e:
                years.read_question(q)
            self.assertIn(words, str(e.exception), q)


if __name__ == "__main__":
    unittest.main()
